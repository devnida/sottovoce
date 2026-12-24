#!/usr/bin/env bash
# Installs this build for the current Linux user as ~/.local/bin/sottovoce, beside
# any packaged ZapFast. Build first: cargo build --release --locked
set -euo pipefail
cd "$(dirname "$0")"

bin="$HOME/.local/bin/sottovoce"
old="$HOME/.local/bin/zapfast-minimal" # this app's name before Sottovoce
apps="${XDG_DATA_HOME:-$HOME/.local/share}/applications"
desktop="$apps/zapfast.desktop"
settings="${XDG_CONFIG_HOME:-$HOME/.config}/zapfast/settings.json"
backup="${XDG_DATA_HOME:-$HOME/.local/share}/sottovoce-backup/$(date +%Y%m%d-%H%M%S)"

if [ ! -x target/release/zapfast ]; then
  echo "Build it first: cargo build --release --locked" >&2
  exit 1
fi
target/release/zapfast --version

mkdir -p "$backup" "$apps" "$(dirname "$bin")"
for file in "$settings" "$desktop"; do
  if [ -f "$file" ]; then cp -p "$file" "$backup/"; fi
done

running() { pgrep -u "$(id -u)" -x 'zapfast|zapfast-minimal|sottovoce' >/dev/null; }
# Ask a running copy to quit, so it saves its own state.
if running; then
  target/release/zapfast quit || true
  for _ in $(seq 40); do running || break; sleep 0.5; done
  if running; then
    echo "Sottovoce or ZapFast is still open: quit it and run this again" >&2
    exit 1
  fi
fi

install -m755 target/release/zapfast "$bin"
if [ ! -f "$desktop" ]; then
  cp packaging/applications/zapfast.desktop "$desktop"
fi
# The tray and notifications ask for this icon by name; the user's copy comes
# before a packaged ZapFast's.
install -Dm644 packaging/icons/zapfast.svg \
  "${XDG_DATA_HOME:-$HOME/.local/share}/icons/hicolor/scalable/apps/zapfast.svg"
sed -i -e "s|^Exec=[^ ]* %U|Exec=$bin %U|" \
  -e "s|^Exec=[^ ]* quit|Exec=$bin quit|" \
  -e "s|^Name=ZapFast$|Name=Sottovoce|" -e "s|^Name=Quit ZapFast$|Name=Quit Sottovoce|" "$desktop"
rm -f "$old"

# Settings saved by the original keep its font and wallpaper: move them to
# this look's. A fresh start already has them.
if [ -f "$settings" ]; then
  python3 - "$settings" <<'P'
import json, os, sys
path = sys.argv[1]
with open(path) as file:
    data = json.load(file)
data["font"] = "inter"
data["show_wallpaper"] = False
temporary = path + ".tmp"
descriptor = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, os.stat(path).st_mode & 0o777)
with os.fdopen(descriptor, "w") as file:
    json.dump(data, file, indent=2)
os.replace(temporary, path)
P
fi
echo "Installed $bin (backup in $backup)"
