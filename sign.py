"""Sign a release locally. Commit the JSON files only after checking the app tests."""
import base64
import json
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parent / "v2"
key = Path.home() / ".local/share/ink-provider-signing/directory.pem"
data = (root / "providers.json").read_bytes()
release = json.loads(data)
out = root / "directory.json"
if out.exists():
    previous = json.loads(base64.b64decode(json.loads(out.read_text())["payload"]))
    if release["version"] <= previous["version"]:
        raise SystemExit("Increase the directory version before signing")
signature = subprocess.run(["openssl", "dgst", "-sha256", "-sign", str(key)],
                           input=data, stdout=subprocess.PIPE, check=True).stdout
out.write_text(json.dumps(dict(payload=base64.b64encode(data).decode(),
                               signature=base64.b64encode(signature).decode())) + "\n")
