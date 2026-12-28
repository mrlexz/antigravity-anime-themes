#!/usr/bin/env python3
import datetime
import glob
import json
import os
import random
import shutil

PLUGINS_DIR = os.path.expanduser("~/.gemini/config/plugins")
DAILY_DIR = os.path.join(PLUGINS_DIR, "daily-anime")
ASSETS_DIR = os.path.join(DAILY_DIR, "assets")
THEMES_DIR = os.path.join(DAILY_DIR, "themes")
STATE_PATH = os.path.join(DAILY_DIR, "state.json")
LOG_PATH = os.path.join(DAILY_DIR, "rotate.log")

SOURCE_PLUGINS = ["uchiha-itachi", "uchiha-madara", "anime-legends"]


def discover_themes():
    found = []
    for plugin in SOURCE_PLUGINS:
        pdir = os.path.join(PLUGINS_DIR, plugin)
        for tpath in sorted(glob.glob(os.path.join(pdir, "themes", "*.json"))):
            try:
                with open(tpath, "r", encoding="utf-8") as f:
                    data = json.load(f)
                wp = data.get("wallpapers", {})
                home_rel = wp.get("home", {}).get("src")
                chat_rel = wp.get("chat", {}).get("src")
                if not home_rel or not chat_rel:
                    continue
                home_abs = os.path.join(pdir, home_rel)
                chat_abs = os.path.join(pdir, chat_rel)
                if os.path.isfile(home_abs) and os.path.isfile(chat_abs):
                    found.append({
                        "id": data.get("id", os.path.splitext(os.path.basename(tpath))[0]),
                        "label": data.get("label", data.get("id", "Anime")),
                        "data": data,
                        "home_abs": home_abs,
                        "chat_abs": chat_abs,
                    })
            except Exception:
                continue
    return found


def atomic_copy(src: str, dst: str):
    tmp = dst + ".tmp"
    shutil.copyfile(src, tmp)
    os.replace(tmp, dst)


def main():
    os.makedirs(ASSETS_DIR, exist_ok=True)
    os.makedirs(THEMES_DIR, exist_ok=True)

    themes = discover_themes()
    if not themes:
        raise RuntimeError("No source anime themes found.")

    state = {}
    if os.path.isfile(STATE_PATH):
        try:
            with open(STATE_PATH, "r", encoding="utf-8") as f:
                state = json.load(f)
        except Exception:
            state = {}

    last_id = state.get("last_id")
    candidates = [t for t in themes if t["id"] != last_id] or themes
    chosen = random.choice(candidates)

    # Copy wallpapers inside daily-anime/assets (regular files, never symlinks)
    atomic_copy(chosen["home_abs"], os.path.join(ASSETS_DIR, "home.svg"))
    atomic_copy(chosen["chat_abs"], os.path.join(ASSETS_DIR, "chat.svg"))

    # Build daily-anime.json preserving the chosen palette and syntax
    src_data = chosen["data"]
    daily_theme = {
        "id": "daily-anime",
        "label": "Daily Anime",
        "mode": src_data.get("mode", "dark"),
        "seeds": src_data.get("seeds", {}),
        "syntax": src_data.get("syntax", {}),
        "wallpapers": {
            "home": {
                "src": "assets/home.svg",
                "rendering": src_data.get("wallpapers", {}).get("home", {}).get("rendering", "auto"),
                "opacity": src_data.get("wallpapers", {}).get("home", {}).get("opacity", 1),
            },
            "chat": {
                "src": "assets/chat.svg",
                "rendering": src_data.get("wallpapers", {}).get("chat", {}).get("rendering", "auto"),
                "opacity": src_data.get("wallpapers", {}).get("chat", {}).get("opacity", 0.92),
            },
        },
    }

    theme_out = os.path.join(THEMES_DIR, "daily-anime.json")
    tmp_json = theme_out + ".tmp"
    with open(tmp_json, "w", encoding="utf-8") as f:
        json.dump(daily_theme, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp_json, theme_out)

    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    new_state = {
        "last_id": chosen["id"],
        "last_label": chosen["label"],
        "updated_at": now,
        "pool_size": len(themes),
    }
    with open(STATE_PATH, "w", encoding="utf-8") as f:
        json.dump(new_state, f, indent=2, ensure_ascii=False)
        f.write("\n")

    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(f"[{now}] Switched Daily Anime -> {chosen['label']} ({chosen['id']}) [pool={len(themes)}]\n")

    print(f"Daily Anime -> {chosen['label']} ({chosen['id']}) [pool={len(themes)}]")


if __name__ == "__main__":
    main()
