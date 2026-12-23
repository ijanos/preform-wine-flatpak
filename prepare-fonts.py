import fcntl
import hashlib
import os
from pathlib import Path
import subprocess
import sys

root = Path(sys.argv[1])
root.mkdir(parents=True, exist_ok=True)
lock = (root / "lock").open("w")
fcntl.flock(lock, fcntl.LOCK_EX)
fonts = root / "fonts"
fonts.mkdir(exist_ok=True)
# Some runtimes omit legacy host fonts from 50-flatpak.conf.
discovery = root / "discovery.conf"
discovery.write_text("""<fontconfig>
  <include>/etc/fonts/fonts.conf</include>
  <dir>/run/host/user-fonts-legacy</dir>
</fontconfig>
""")
os.environ["FONTCONFIG_FILE"] = str(discovery)
files = subprocess.check_output(["fc-list", ":outline=true", "-f", "%{file}\n"])
stale = set(fonts.iterdir())
for path in set(files.splitlines()):
    link = fonts / (hashlib.sha256(path).hexdigest() + Path(os.fsdecode(path)).suffix)
    if link in stale:
        stale.remove(link)
    else:
        link.symlink_to(os.fsdecode(path))
for link in stale:
    link.unlink()

temp = root / "fonts.tmp"
temp.write_text("""<fontconfig>
  <include>/etc/fonts/fonts.conf</include>
  <reset-dirs/>
  <dir prefix="relative">fonts</dir>
  <cachedir prefix="xdg">fontconfig</cachedir>
</fontconfig>
""")
temp.replace(root / "fonts.conf")
