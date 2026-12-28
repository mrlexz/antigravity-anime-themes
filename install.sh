#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PLUGINS_DEST="${HOME}/.gemini/config/plugins"
PLIST_LABEL="com.antigravity.daily-anime-theme"
PLIST_PATH="${HOME}/Library/LaunchAgents/${PLIST_LABEL}.plist"
ENABLE_DAILY=false

for arg in "$@"; do
  case "$arg" in
    --daily) ENABLE_DAILY=true ;;
    -h|--help)
      echo "Usage: ./install.sh [--daily]"
      echo "  --daily   Also schedule macOS launchd to rotate Daily Anime every morning at 08:00."
      exit 0
      ;;
  esac
done

mkdir -p "${PLUGINS_DEST}"

for plugin in uchiha-itachi uchiha-madara anime-legends daily-anime; do
  rm -rf "${PLUGINS_DEST}/${plugin}"
  cp -R "${SCRIPT_DIR}/plugins/${plugin}" "${PLUGINS_DEST}/${plugin}"
  echo "Installed plugin: ${plugin}"
done

# Initialize Daily Anime with a random character
python3 "${PLUGINS_DEST}/daily-anime/rotate.py"

if [[ "${ENABLE_DAILY}" == true ]]; then
  if [[ "$(uname -s)" == "Darwin" ]]; then
    mkdir -p "${HOME}/Library/LaunchAgents"
    cat > "${PLIST_PATH}" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key>
  <string>${PLIST_LABEL}</string>
  <key>ProgramArguments</key>
  <array>
    <string>/usr/bin/python3</string>
    <string>${PLUGINS_DEST}/daily-anime/rotate.py</string>
  </array>
  <key>StartCalendarInterval</key>
  <dict>
    <key>Hour</key>
    <integer>8</integer>
    <key>Minute</key>
    <integer>0</integer>
  </dict>
  <key>StandardOutPath</key>
  <string>${PLUGINS_DEST}/daily-anime/launchd.out.log</string>
  <key>StandardErrorPath</key>
  <string>${PLUGINS_DEST}/daily-anime/launchd.err.log</string>
</dict>
</plist>
EOF
    launchctl unload -w "${PLIST_PATH}" 2>/dev/null || true
    launchctl load -w "${PLIST_PATH}"
    echo "Scheduled Daily Anime auto-rotation at 08:00 AM via launchd."
  else
    echo "Note: --daily auto-scheduling uses macOS launchd. On Linux, add a cron entry:"
    echo "  0 8 * * * /usr/bin/python3 ${PLUGINS_DEST}/daily-anime/rotate.py"
  fi
fi

echo ""
echo "Done! Open Antigravity -> Settings > Appearance > Preset to apply any theme."
