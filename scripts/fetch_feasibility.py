"""Run on the download host with Python 3.8+ and curl in a dedicated directory."""
import json
import os
from pathlib import Path
import re
import subprocess
import time

DS = 'aia.lev1_euv_12s[:#76254317,#76254311,#76254312,#152803482,#152803483,#152803477,#192041658,#192041652,#192041653,#87508463,#87508457,#87508458]{image,spikes}'
BASE = os.environ.get("JSOC_BASE", "https://jsoc.stanford.edu").rstrip("/")
CURL = ["curl", "-q", "-fsSL", "--connect-timeout", "20", "--max-time", "600"]
STATE = Path("feasibility-request.json")
SERIES = DS.split("[")[0]


def query(**params):
    args = CURL + ["-G", BASE + "/cgi-bin/ajax/jsoc_fetch"]
    for key, value in dict(format="json", **params).items():
        args.extend(["--data-urlencode", f"{key}={value}"])
    reply = json.loads(subprocess.check_output(args))
    if int(reply["status"]) not in (0, 1, 2, 6) or reply.get("error"):
        raise SystemExit(reply)
    return reply


def identify(path):
    with path.open("rb") as stream:
        header = stream.read(65536)
    match = re.search(rb"DRMS_ID\s*=\s*'aia\.lev1_euv_12s:(\d+):(image|spikes)\s*'", header)
    if not header.startswith(b"SIMPLE  =") or not match or path.stat().st_size % 2880:
        raise SystemExit(f"Check FITS file {path}")
    rec, segment = (s.decode() for s in match.groups())
    suffix = "image_lev1" if segment == "image" else "spikes"
    return f"{SERIES}.{rec}.{suffix}.fits"


def main():
    expected = {f"{SERIES}.{rec}.{seg}.fits" for rec in re.findall(r"#(\d+)", DS)
                for seg in ("image_lev1", "spikes")}
    if STATE.exists():
        reply = json.loads(STATE.read_text())
    else:
        email = os.environ.get("JSOC_EMAIL") or input("Registered JSOC email: ").strip()
        if "@" not in email:
            raise SystemExit("A registered address is required")
        reply = query(op="exp_request", ds=DS, method="url", protocol="fits",
                      notify=email, requester=email.split("@")[0])
        STATE.write_text(json.dumps(reply))
    if int(reply["status"]) != 0:
        rid = reply["requestid"]
        print("Request", rid, flush=True)
        for _ in range(120):
            time.sleep(30)
            reply = query(op="exp_status", requestid=rid)
            if int(reply["status"]) == 0:
                break
        else:
            raise SystemExit("Still queued. Rerun in this directory to resume.")
    if len(reply["data"]) != len(expected):
        raise SystemExit(f"Expected {len(expected)} files, check request {reply.get('requestid')}")
    for i, item in enumerate(reply["data"]):
        url = "/".join([BASE, reply["dir"].strip("/"), item["filename"].lstrip("/")])
        marker = Path(f"download-{i}.json")
        if marker.exists():
            old_url, name = json.loads(marker.read_text())
            if old_url == url and name in expected and Path(name).exists() and identify(Path(name)) == name:
                expected.remove(name)
                continue
        part = Path(f"download-{i}.part")
        subprocess.run(CURL + ["--retry", "4", "-o", str(part), url], check=True)
        name = identify(part)
        if name not in expected:
            raise SystemExit(f"Unexpected or duplicate file {name}")
        if Path(name).exists():
            raise SystemExit(f"Refusing to overwrite {name}")
        part.rename(name)
        marker.write_text(json.dumps([url, name]))
        expected.remove(name)
        print(name, flush=True)
    print("All 24 files accounted for.")


if __name__ == "__main__":
    main()
