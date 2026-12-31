# Accented & Spanish Keyboard Setup (Lubuntu Plasma, Lubuntu LXQt, CachyOS COSMIC)

Using OS-level XKB keyboard settings avoids web-app input bugs (such as Google Sheets intercepting `'` or breaking Google Input Tools) and works consistently across browsers, terminals, and desktop apps.

**Both** **Compose Key** and **US International with dead keys** are standard XKB features and work identically across **KDE Plasma**, **LXQt**, and **COSMIC**.  Use only one.

- **Recommended: Compose Key** — identical keystrokes on all three desktops, supports `char + '` order (as well as `' + char`), and never interferes with typing normal apostrophes (`'`) in code or English.
- **Alternative: US International with dead keys** — faster for continuous Spanish typing (`'` followed by a vowel), with an `AltGr dead keys` variant if you want `'` to stay a normal apostrophe unless holding Right Alt.

*(Note: If you use **AltGr dead keys**, assign a Compose key other than Right Alt—such as **Menu** or **Right Super**—so they do not conflict.)*

---

## Quickstart (CLI One-Shot — Compose Key = Right Alt)

Each block below sets **Right Alt** as the Compose Key (`compose:ralt`; substitute `compose:menu` or `compose:rwin` if preferred), makes it persistent across logins, and applies it right away.

Test immediately by tapping keys sequentially (do not hold): **Right Alt**, `a`, `'` → `á` | **Right Alt**, `n`, `~` → `ñ` | **Right Alt**, `?`, `?` → `¿`.

### Lubuntu with LXQt (X11)
Active immediately + persistent across logins (no restart or re-login needed):
```bash
mkdir -p ~/.config/autostart
cat <<'EOF' > ~/.config/autostart/compose-key.desktop
[Desktop Entry]
Type=Application
Name=Compose Key
Exec=setxkbmap -option compose:ralt
OnlyShowIn=LXQt;
EOF
setxkbmap -option compose:ralt
setxkbmap -query
```
*(Should show `options: compose:ralt`.)*

### Lubuntu with KDE Plasma (5.27, Wayland)
Writes `~/.config/kxkbrc` and signals KWin/Plasma to reload immediately (log out and back in if an already-open app doesn't pick it up):
```bash
kwriteconfig5 --file kxkbrc --group Layout --key ResetOldOptions true
kwriteconfig5 --file kxkbrc --group Layout --key Options "compose:ralt"
dbus-send --session --type=signal /Layouts org.kde.keyboard.reloadConfig
dbus-send --session --type=method_call --dest=org.kde.KWin /KWin org.kde.KWin.reconfigure
```

### CachyOS with COSMIC (Wayland)
Updates `~/.config/cosmic/com.system76.CosmicComp/v1/xkb_config` (COSMIC watches this file and usually applies it immediately; if not, log out and back in):
```bash
cfg=~/.config/cosmic/com.system76.CosmicComp/v1/xkb_config
if [ -f "$cfg" ]; then
  sed -i -E 's/options: (None|Some\([^)]*\)),/options: Some("compose:ralt"),/' "$cfg"
else
  mkdir -p "$(dirname "$cfg")"
  printf '(\n    rules: "",\n    model: "pc105",\n    layout: "us",\n    variant: "",\n    options: Some("compose:ralt"),\n)\n' > "$cfg"
fi
grep 'options:' "$cfg"
```

---

## Quick Comparison

| Distribution / Desktop | Display Server | Compose Key | US International Layout | Chrome Wayland Flag |
|---|---|---|---|---|
| **Lubuntu (KDE Plasma 5.27)** | Wayland | **System Settings → Input Devices → Keyboard → Advanced** → *Position of Compose key* | **System Settings → Input Devices → Keyboard → Layouts** → *English (US, intl., with dead keys)* | Recommended if accents fail in Chrome |
| **Lubuntu (LXQt)** | X11 | `localectl` + LXQt **Session Settings → Autostart** (`setxkbmap -option compose:ralt`) | **Preferences → LXQt Settings → Keyboard and Mouse → Keyboard Layout** → **Add** → *English (US, intl., with dead keys)* | Not needed (X11) |
| **CachyOS (COSMIC)** | Wayland | **COSMIC Settings → Input Devices → Keyboard → Special Character Entry → Compose Key** | **COSMIC Settings → Input Devices → Keyboard → Input Sources** → *English (US, intl., with dead keys)* | Recommended if accents fail in Chrome |

---

## 1. Lubuntu with KDE Plasma (5.27, Wayland)

### Option A: Compose Key
1. Open **System Settings → Input Devices → Keyboard → Advanced** tab.
2. Check **Configure keyboard options**.
3. Expand **Position of Compose key** and select a key (e.g., **Right Alt** or **Menu**).
4. Click **Apply**.

### Option B: US International with Dead Keys
1. Open **System Settings → Input Devices → Keyboard → Layouts** tab.
2. Check **Configure layouts**.
3. Click **+ Add...** and choose:
   - **Layout:** `English (US)`
   - **Variant:** `English (US, intl., with dead keys)` (or `English (intl., with AltGr dead keys)`)
4. Click **Apply** and switch layouts via the system tray indicator or shortcut under **Switching Policy / Main shortcuts**.

---

## 2. Lubuntu with LXQt (X11)

### Option A: Compose Key
1. Apply immediately for the current session (e.g., **Right Alt**; alternatives: `compose:menu`, `compose:rwin`):
   ```bash
   setxkbmap -option compose:ralt
   setxkbmap -query   # should show: options: compose:ralt
   ```
2. Persist system-wide for X11:
   ```bash
   sudo localectl set-x11-keymap us "" "" compose:ralt
   ```
3. Add an LXQt Autostart entry (ensures LXQt keeps the option on login):
   - Open **Preferences → LXQt Settings → Session Settings → Autostart → Add**
   - **Name:** `Compose Key`
   - **Command:** `setxkbmap -option compose:ralt`

CLI equivalent (`~/.config/autostart/compose-key.desktop`):
```bash
mkdir -p ~/.config/autostart
cat <<'EOF' > ~/.config/autostart/compose-key.desktop
[Desktop Entry]
Type=Application
Name=Compose Key
Exec=setxkbmap -option compose:ralt
OnlyShowIn=LXQt;
EOF
```

### Option B: US International with Dead Keys
1. Open **Preferences → LXQt Settings → Keyboard and Mouse** (or run `lxqt-config-input`) and select the **Keyboard Layout** tab.
2. Click **Add**, choose **English (US)**, and select **English (US, intl., with dead keys)** (or **English (intl., with AltGr dead keys)**).
3. Click **Apply**.

CLI equivalent:
```bash
setxkbmap -layout us -variant intl
sudo localectl set-x11-keymap us "" intl
# Or "altgr-intl" for AltGr dead keys
```

---

## 3. CachyOS with COSMIC (Wayland)

### Option A: Compose Key
1. Open **COSMIC Settings → Input Devices → Keyboard**.
2. Under **Special Character Entry**, select **Compose Key**.
3. Assign a key (e.g., **Right Alt** or **Menu**).

### Option B: US International with Dead Keys
1. Open **COSMIC Settings → Input Devices → Keyboard**.
2. Under **Input Sources**, add **English (US, intl., with dead keys)** (or **English (intl., with AltGr dead keys)**).

*(COSMIC stores XKB settings in `~/.config/cosmic/com.system76.CosmicComp/v1/xkb_config`.)*

Modified: .config/cosmic/com.system76.CosmicComp/v1/xkb_config — changed a single line:
      • options: None, → options: Some("compose:ralt"),

---

## 4. Chrome / Chromium on Wayland (Plasma & COSMIC)

If Compose or dead keys work in native desktop apps (like Kate or terminal) but do not register inside Chrome or Google Sheets on Wayland:

1. Open `chrome://flags/#ozone-platform-hint` in Chrome.
2. Set **Preferred Ozone platform** to **Wayland** (or **Auto**).
3. Click **Relaunch**.

---

## 5. Spanish Keystroke Reference

### Compose Key *(tap keys sequentially, do not hold)*
- **Compose**, `a`, `'` (or **Compose**, `'`, `a`) → **á** *(same for `e`, `i`, `o`, `u` and uppercase `A`–`U`)*
- **Compose**, `n`, `~` (or **Compose**, `~`, `n`) → **ñ** / **Ñ**
- **Compose**, `u`, `"` → **ü** / **Ü**
- **Compose**, `?`, `?` → **¿**
- **Compose**, `!`, `!` → **¡**

### US International with Dead Keys *(press accent key first, then letter)*
- `'` then `a` → **á** *(press `'` then `Space` for a plain apostrophe)*
- `~` then `n` → **ñ**
- `"` then `u` → **ü**
- `Right Alt + ?` → **¿** | `Right Alt + !` → **¡**
