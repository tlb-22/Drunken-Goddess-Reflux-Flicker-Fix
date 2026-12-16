"""Rebuild the offline decoder without local source paths in the Wasm module."""
from pathlib import Path
import base64
import os
import re
import subprocess

here = Path(__file__).resolve().parent
page = here.parent / "index.html"
target = "wasm32-unknown-unknown"
cargo = Path(os.environ.get("CARGO_HOME", Path.home() / ".cargo")).resolve()
env = os.environ.copy()
env["CARGO_TARGET_DIR"] = str(here / "target")
# Encoded flags handle spaces, including in the checkout path.
env["CARGO_ENCODED_RUSTFLAGS"] = "\x1f".join(
    "--remap-path-prefix=" + str(path) + "=" + alias
    for path, alias in [(Path.home(), "/host"), (here.parent, "/build"), (cargo, "/cargo")]
)
subprocess.run(["cargo", "build", "--release", "--locked", "--target", target],
               cwd=here, env=env, check=True)
blob = (here / "target" / target / "release" / "waitcheer_block.wasm").read_bytes()
if not blob.startswith(b"\0asm") or any(str(p).encode() in blob for p in (Path.home(), here, cargo)):
    raise SystemExit("Invalid decoder or local path found. No file was updated.")
text = page.read_text(encoding="utf-8")
text, n = re.subn(r'(?<=id="decoder">)[A-Za-z0-9+/=]+(?=</script>)',
                  base64.b64encode(blob).decode("ascii"), text)
if n != 1:
    raise SystemExit("Decoder placeholder missing or duplicated.")
page.write_bytes(text.encode("utf-8"))
