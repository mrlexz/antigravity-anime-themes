# Antigravity Anime Themes

A curated collection of **12 theatrical dark-mode anime UI themes** with **60fps Live2D-style animated SVG wallpapers** (Home & Chat) and an optional **Daily Anime auto-rotator** for Google Antigravity.

## Preview Gallery

| Uchiha Itachi | Uchiha Madara | Gojo Satoru |
| :---: | :---: | :---: |
| ![Uchiha Itachi](previews/itachi.jpg) | ![Uchiha Madara](previews/madara.jpg) | ![Gojo Satoru](previews/gojo.jpg) |
| **Ryomen Sukuna** | **Sung Jin-Woo** | **Roronoa Zoro** |
| ![Ryomen Sukuna](previews/sukuna.jpg) | ![Sung Jin-Woo](previews/jinwoo.jpg) | ![Roronoa Zoro](previews/zoro.jpg) |
| **Luffy Gear 5** | **Ichigo Kurosaki** | **Tanjiro Kamado** |
| ![Luffy Gear 5](previews/luffy.jpg) | ![Ichigo Kurosaki](previews/ichigo.jpg) | ![Tanjiro Kamado](previews/tanjiro.jpg) |
| **Killua Zoldyck** | **Levi Ackerman** | **Eren Yeager** |
| ![Killua Zoldyck](previews/killua.jpg) | ![Levi Ackerman](previews/levi.jpg) | ![Eren Yeager](previews/eren.jpg) |

## Highlights

- **Theatrical Anime Key Visuals + 60fps CSS Animations:** Smooth breathing/floating character motion, glowing Sharingan / Six Eyes / Susanoo ocular flares, billowing cloaks & hair, drifting mist, and rising signature embers/sparks.
- **Distraction-Free Chat Wallpapers:** Every theme pairs its dramatic Home artwork with an ultra-dark, low-contrast Chat wallpaper so prose and code blocks stay razor-sharp.
- **WCAG AA Verified Palettes:** All text, primary controls, links, status badges, and syntax comments meet WCAG AA contrast thresholds.
- **Reduced-Motion Friendly:** All animations automatically pause when `prefers-reduced-motion: reduce` is enabled.
- **Daily Anime Auto-Rotator (macOS):** Optional `Daily Anime` preset that automatically switches to a random character every morning at **08:00 AM** (never repeating yesterday, zero AI tokens).

## Included Plugins

| Plugin Directory | Themes Included |
| :--- | :--- |
| `plugins/anime-legends` | All **12 animated anime themes** in one bundle: **Uchiha Itachi**, **Uchiha Madara**, **Gojo Satoru**, **Ryomen Sukuna**, **Sung Jin-Woo**, **Roronoa Zoro**, **Luffy Gear 5**, **Ichigo Kurosaki**, **Tanjiro Kamado**, **Killua Zoldyck**, **Levi Ackerman**, **Eren Yeager** |
| `plugins/daily-anime` | **Daily Anime** — Auto-rotating preset pulling from all themes inside `anime-legends` |

## Quick Install

```bash
git clone https://github.com/mrlexz/antigravity-anime-themes.git
cd antigravity-anime-themes
./install.sh
```

To also enable **automatic daily rotation at 08:00 AM** on macOS:

```bash
./install.sh --daily
```

### Applying a Theme in Antigravity

1. Open **Settings > Appearance > Preset** (or the **Plugins Manager > Themes** tab).
2. Choose any character theme — or select **Daily Anime** once if you enabled daily auto-rotation.
3. Open **New chat** (Home) or any conversation to see the animated wallpapers in action.

## Daily Anime Commands

Roll a new random character immediately:

```bash
python3 ~/.gemini/config/plugins/daily-anime/rotate.py
```

Disable the macOS daily schedule without uninstalling themes:

```bash
launchctl unload -w ~/Library/LaunchAgents/com.antigravity.daily-anime-theme.plist
```

## Uninstall

```bash
./uninstall.sh
```

## License

MIT License — see [LICENSE](LICENSE) for details. Fan-inspired theme collection; all anime characters belong to their respective creators and studios.
