from pathlib import Path
import argparse
import plistlib
import shutil
import zipfile

parser = argparse.ArgumentParser()
parser.add_argument("--install", action="store_true")
args = parser.parse_args()
root = Path(__file__).resolve().parent
plistlib.loads((root / "info.plist").read_bytes())
dist = root / "dist"
dist.mkdir(exist_ok=True)
package = dist / "Keyboard-Settings.alfredworkflow"
with zipfile.ZipFile(package, "w", zipfile.ZIP_DEFLATED) as archive:
    archive.write(root / "info.plist", "info.plist")
    archive.write(root / "LICENSE", "LICENSE")
print(f"Built: {package}")
if args.install:
    target = Path.home() / "Library/Application Support/Alfred/Alfred.alfredpreferences/workflows/user.workflow.BHRON-KEYBOARD-SETTINGS"
    target.mkdir(parents=True, exist_ok=True)
    shutil.copy2(root / "info.plist", target / "info.plist")
    print(f"Installed: {target}")
