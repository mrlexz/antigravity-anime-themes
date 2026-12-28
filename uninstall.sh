#!/usr/bin/env bash
set -euo pipefail

PLUGINS_DEST="${HOME}/.gemini/config/plugins"
PLIST_PATH="${HOME}/Library/LaunchAgents/com.antigravity.daily-anime-theme.plist"

if [[ -f "${PLIST_PATH}" ]]; then
  launchctl unload -w "${PLIST_PATH}" 2>/dev/null || true
  rm -f "${PLIST_PATH}"
  echo "Removed macOS LaunchAgent schedule."
fi

for plugin in uchiha-itachi uchiha-madara anime-legends daily-anime; do
  if [[ -d "${PLUGINS_DEST}/${plugin}" ]]; then
    rm -rf "${PLUGINS_DEST}/${plugin}"
    echo "Removed plugin: ${plugin}"
  fi
done

echo "Done! Switch back to Default under Antigravity -> Settings > Appearance > Preset."
