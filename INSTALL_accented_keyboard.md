# Accented & Spanish Keyboard Setup (Lubuntu Plasma, Lubuntu Xfce, CachyOS COSMIC)

Using OS-level XKB keyboard settings avoids web-app input bugs (such as Google Sheets intercepting `'` or breaking Google Input Tools) and works consistently across browsers, terminals, and desktop apps.

**Both** **Compose Key** and **US International with dead keys** are standard XKB features and work identically across **KDE Plasma**, **Xfce**, and **COSMIC**.  Use only one.

- **Recommended: Compose Key** — identical keystrokes on all three desktops, supports `char + '` order (as well as `' + char`), and never interferes with typing normal apostrophes (`'`) in code or English.
- **Alternative: US International with dead keys** — faster for continuous Spanish typing (`'` followed by a vowel), with an `AltGr dead keys` variant if you want `'` to stay a normal apostrophe unless holding Right Alt.

*(Note: If you use **AltGr dead keys**, assign a Compose key other than Right Alt—such as **Menu** or **Right Super**—so they do not conflict.)*

---

## Quick Comparison

| Distribution / Desktop | Display Server | Compose Key | US International Layout | Chrome Wayland Flag |
|---|---|---|---|---|
| **Lubuntu (KDE Plasma 5.27)** | Wayland | **System Settings → Input Devices → Keyboard → Advanced** → *Position of Compose key* | **System Settings → Input Devices → Keyboard → Layouts** → *English (US, intl., with dead keys)* | Recommended if accents fail in Chrome |
| **Lubuntu (Xfce)** | X11 | **Settings → Keyboard → Layout** → uncheck *Use system defaults* → **Compose key** | Same **Layout** tab → **Add** → *English (US, intl., with dead keys)* | Not needed (X11) |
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

## 2. Lubuntu with Xfce (X11)

### Option A: Compose Key
1. Open **Settings → Keyboard** (or run `xfce4-keyboard-settings`) and select the **Layout** tab.
2. Uncheck **Use system defaults**.
3. Set the **Compose key** option (e.g., **Right Alt**, **Menu**, or **Right Win**).

CLI equivalent:
```bash
xfconf-query -c keyboard-layout -p /Default/XkbOptions -s "compose:ralt"
# Alternatives: compose:menu, compose:rwin
```

### Option B: US International with Dead Keys
1. On the same **Layout** tab (with **Use system defaults** unchecked), click **Add**.
2. Expand **English (US)** and select **English (US, intl., with dead keys)** (or **English (intl., with AltGr dead keys)**).
3. Click **OK**.

CLI equivalent:
```bash
xfconf-query -c keyboard-layout -p /Default/XkbLayout -s "us"
xfconf-query -c keyboard-layout -p /Default/XkbVariant -s "intl"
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
