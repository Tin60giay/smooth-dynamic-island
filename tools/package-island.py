"""Package the Windows x64 fork. Run after cargo build --release --locked -p smooth-shell."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import zipfile

root = Path(__file__).resolve().parents[1]
os.chdir(root)
out = root / "out" / "island-release"
out.mkdir(parents=True, exist_ok=True)
asset = out / "Smooth-Dynamic-Island-win-x64.zip"
exe = root / "target/release/smooth.exe"
rust = subprocess.check_output(["rustc", "-vV"], text=True)
host = next(line.split()[1] for line in rust.splitlines() if line.startswith("host:"))
if not host.startswith("x86_64-pc-windows-"):
    raise SystemExit("Build and package with an x64 Windows host toolchain.")
metadata = json.loads(subprocess.check_output(
    ["cargo", "metadata", "--locked", "--format-version", "1", "--filter-platform", host]
))
rust_docs = Path(subprocess.check_output(["rustc", "--print", "sysroot"], text=True).strip()) / "share/doc/rust"
notices = ["Smooth Dynamic Island", rust, "Workspace and dependency licenses (including build dependencies)"]
with zipfile.ZipFile(asset, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    z.write(exe, "smooth.exe")
    for name in ("LICENSE", "NOTICE.md", "README.md", "docs/images/dynamic-island.png"):
        z.write(name, name)
    for package in metadata["packages"]:
        folder = Path(package["manifest_path"]).parent
        key = package["name"] + "-" + package["version"]
        origin = "https://crates.io/crates/" + package["name"] + "/" + package["version"] if package["source"] else "workspace"
        notices.append(f"{key}   {package['license']}   {origin}")
        files = [p for p in folder.iterdir() if p.is_file() and p.name.upper().startswith(("LICENSE", "NOTICE", "COPYING", "UNLICENSE"))]
        if package["source"] and not files:
            raise SystemExit(f"Missing license for {key}")
        for path in sorted(files):
            z.write(path, f"licenses/{key}/{path.name}")
    z.write(rust_docs / "COPYRIGHT-library.html", "licenses/rust/COPYRIGHT-library.html")
    for path in sorted((rust_docs / "licenses").glob("*.txt")):
        z.write(path, f"licenses/rust/licenses/{path.name}")
    if "LLVM_MINGW_ROOT" in os.environ:
        z.write(Path(os.environ["LLVM_MINGW_ROOT"]) / "LICENSE.TXT", "licenses/llvm-mingw/LICENSE.TXT")
    z.writestr("THIRD-PARTY.txt", "\n".join(notices) + "\n")
    z.writestr("smooth.exe.sha256", hashlib.sha256(exe.read_bytes()).hexdigest() + "  smooth.exe\n")
digest = hashlib.sha256(asset.read_bytes()).hexdigest()
(out / "SHA256SUMS.txt").write_text(f"{digest}  {asset.name}\n", encoding="ascii")
print(digest, asset.name)
