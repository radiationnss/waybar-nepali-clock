# Waybar Nepali Clock (AD/BS Toggle)

A plug-and-play Waybar module that displays the Nepali Date (BS) in Devanagari and toggles to English (AD) on click.

![Waybar calendar toggle demo](assets/waybar.gif)

## Features

- 📅 **BS/AD Toggle**: Click to switch formats instantly.
- 🇳🇵 **Devanagari Support**: Shows `५ माघ, सोमवार` style dates.
- 🚀 **Python Powered**: No `node_modules` hell. Just one Python script.
- 🎨 **Ready to Style**: Comes with built-in CSS styling.

## Installation

### 1. Install Dependencies

You just need Python 3 and a font for icons (Nerd Font recommended).

```bash
# Arch Linux
sudo pacman -S python

# Ubuntu / Debian
sudo apt install python3
```

### 2. Copy Files

Copy these files to your config folder (`~/.config/waybar/`):

- `config.jsonc`
- `style.css`
- `scripts/clock_toggle.py`

### 3. Make Executable

Run this terminal command to let the script run:

```bash
chmod +x ~/.config/waybar/scripts/clock_toggle.py
```

### 4. Run!

Reload Waybar (usually `Super + Shift + R` or `killall waybar && waybar`).

---

## Configuration Snippet (Manual Setup)

If you are adding this to your _existing_ config, copy this block:

**`config.jsonc`**:

```jsonc
"custom/clock": {
    "interval": 1,
    "exec": "python3 ~/.config/waybar/scripts/clock_toggle.py",
    "on-click": "python3 ~/.config/waybar/scripts/clock_toggle.py toggle",
    "return-type": "json",
    "format": "<span foreground='#f5c2e7'>   </span>{}"
}
```

**`style.css`**:

```css
#custom-clock {
  color: #eba0ac;
  border-bottom: 2px solid #eba0ac;
  margin: 0 4px;
}
```
