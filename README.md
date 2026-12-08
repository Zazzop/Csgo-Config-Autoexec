<div align="center">

# 🎯 Zazzop CS2 Competitive Config

**One key. Ten pro crosshairs. Ready to play.**

![Game](https://img.shields.io/badge/Game-Counter--Strike%202-orange?style=for-the-badge&logo=counterstrike&logoColor=white)
![Pros](https://img.shields.io/badge/Pro%20Setups-HLTV%202025%20Top%2010-blue?style=for-the-badge)
![Updated](https://img.shields.io/badge/Updated-December%202026-brightgreen?style=for-the-badge)

[🚀 Install](#install) • [🏆 Pro Crosshairs](#pros) • [⌨️ Keys](#keys) • [🛠️ Customize](#customize) • [❓ Help](#help)

</div>

---

Hi! 👋 This is my old CS:GO autoexec, rebuilt for Counter-Strike 2. Want to try donk's crosshair? Press <kbd>F3</kbd>. Want yours back? Press <kbd>F1</kbd>. That's it.

<a id="install"></a>

## 🚀 Install in 4 Steps

### 1️⃣ Download

Click the green **Code** button at the top of this page, choose **Download ZIP**, and extract it.

### 2️⃣ Open your cfg folder

In Steam, right-click **Counter-Strike 2 → Manage → Browse local files**, then go to `game\csgo\cfg`.

<details>
<summary>📂 Show the usual full path</summary>

```
C:\Program Files (x86)\Steam\steamapps\common\Counter-Strike Global Offensive\game\csgo\cfg
```

</details>

### 3️⃣ Copy the files

Drop all the `.cfg` files into that folder.

> [!WARNING]
> Already have an `autoexec.cfg`? Rename it to `autoexec_backup.cfg` first, so you don't lose it.

### 4️⃣ Add the launch option

Right-click **Counter-Strike 2 → Properties → Launch Options** and paste:

```
-console -novid +exec autoexec.cfg
```

✅ **Done!** Start the game, open the console with <kbd>~</kbd> and look for `Zazzop CS2 autoexec loaded`.

<a id="pros"></a>

## 🏆 Pro Crosshairs

Each key loads the player's **crosshair and viewmodel**.

| Key | Rank | Player | Team |
|:---:|:----:|--------|------|
| <kbd>F1</kbd> | ⭐ | **Zazzop** (mine) | – |
| <kbd>F2</kbd> | 🥇 | **ZywOo** | Vitality |
| <kbd>F3</kbd> | 🥈 | **donk** | Spirit |
| <kbd>F4</kbd> | 🥉 | **ropz** | Vitality |
| <kbd>F5</kbd> | 4 | **m0NESY** | Falcons |
| <kbd>F6</kbd> | 5 | **sh1ro** | Spirit |
| <kbd>F7</kbd> | 6 | **molodoy** | FURIA |
| <kbd>F8</kbd> | 7 | **flameZ** | Vitality |
| <kbd>F9</kbd> | 8 | **frozen** | FaZe |
| <kbd>F10</kbd> | 9 | **KSCERATO** | FURIA |
| <kbd>F11</kbd> | 10 | **Spinx** | MOUZ |

<details>
<summary>📋 <b>Share codes</b> (click to open, then use the copy button)</summary>

<br>

Only want the crosshair? Import a code under **Settings → Game → Crosshair**.

**ZywOo**
```
CS8OnDnEM6wxb399PxBaMStOMrBFfwGz3yicDNDndzZowM
```
**donk**
```
CSaTx2C7rk3mOaxNSNh9JCskMX8vAD6rEaEUnC83qusjsb
```
**ropz**
```
CSUxjvBKxbaTKG5sfdufqzDvzeAiaTuveQmT6XFOvWmvAc
```
**m0NESY**
```
CSAEKdatyxyWi78fN5TjTKEMyJ3P59VHNqrVAW7yuKT4PF
```
**sh1ro**
```
CSBxKrcaLUVjhUmOKLuKNiNL9ZnKVo475iaKFOGKEDDO3Z
```
**molodoy**
```
CSh6cDwObZ4jahyG8EJtLvFxpLssOsqXkt4KnrpqoGCySZ
```
**flameZ**
```
CSCTWJSVydL9ecJ292AFNuNd7tj4qfJTDzV34iQqryCjhj
```
**KSCERATO**
```
CSpKpvH5JUnPNt2xCxniRnQhkVQTGnrJSpcBbemTVzZYqk
```
**Spinx**
```
CSqvLJtn4UrvzStpGJP9PjwVCYhsA44tkbwDWbeiLZKGhF
```

*No code for frozen: use <kbd>F9</kbd> instead.*

</details>

<a id="keys"></a>

## ⌨️ Gameplay Keys

| Key | What it does |
|:---:|--------------|
| 🖱️ <kbd>Wheel Down</kbd> | 🦘 Jump |
| 🖱️ <kbd>Wheel Up</kbd> | 🔁 Previous weapon |
| 🖱️ <kbd>Mouse4</kbd> | 🤚 Switch hands |
| 🖱️ <kbd>Mouse5</kbd> | 💥 Flashbang |
| <kbd>V</kbd> | 🎙️ Voice chat |
| <kbd>H</kbd> | 🔊 Change game volume |
| <kbd>K</kbd> <kbd>L</kbd> <kbd>O</kbd> <kbd>P</kbd> | 🔫 Viewmodel presets |

<a id="customize"></a>

## 🛠️ Make It Yours

Open `autoexec.cfg` with Notepad and change what you like:

| Line | Meaning |
|------|---------|
| `sensitivity 2.0` | 🖱️ Mouse sensitivity |
| `fps_max 300` | 📈 FPS limit (`0` = unlimited) |
| `volume 0.5` | 🔊 Game volume |
| `bind "mouse5" "slot7"` | ⌨️ Key binding |

Your own crosshair lives in `my_crosshair.cfg`. Save, then type `exec autoexec` in the console.

<details>
<summary>🖥️ <b>My video and mouse settings</b> (set these manually)</summary>

<br>

- **Resolution:** 1024x768 (4:3), highest refresh rate, V-Sync off
- **Mouse:** 400 DPI, 1000 Hz, Windows pointer speed 6/11

</details>

<a id="help"></a>

## ❓ Something Not Working?

<details>
<summary>😕 My settings don't load</summary>

<br>

Check that the file is in `game\csgo\cfg` and is not secretly named `autoexec.cfg.txt`. You can also type `exec autoexec` in the console.

</details>

<details>
<summary>🔒 The console won't open</summary>

<br>

Turn on **Settings → Game → Enable Developer Console**.

</details>

<details>
<summary>⚠️ The console says "Unknown command"</summary>

<br>

A CS2 update may have removed that command. Delete the line.

</details>

<details>
<summary>💻 F keys do nothing</summary>

<br>

On a laptop, try them together with <kbd>Fn</kbd>.

</details>

---

## ℹ️ Good to Know

> [!NOTE]
> This config has **not been tested in game yet**. The crosshair commands follow the September 2026 system and were compiled from third-party guides.

- 🏅 Ranking: [HLTV Top 20 players of 2025](https://www.hltv.org/news/43492/top-20-players-of-2025-introduction)
- 📊 Player settings: [TinyBoost](https://tinyboost.app/configs/players) and [ProSettings](https://prosettings.net/), as of 8 December 2026. Pros change settings often.
- 📝 Where sources disagree, there is a note at the top of the matching `pro_*.cfg` file.

<details>
<summary>🔄 <b>What changed from the CS:GO version?</b></summary>

<br>

- Removed the jumpthrow bind: CS2 ignores binds that combine jump and attack on official servers.
- Removed `r_cleardecals` from the movement keys.
- Removed network (`cl_interp`, `cl_updaterate`, `cl_cmdrate`), weapon bob and `cl_righthand` commands, which no longer work in CS2.
- Removed `config.cfg` and `video.txt`, which were CS:GO files.
- Removed some other old lines that were minor or could not be verified for CS2.

</details>

<div align="center">

**GLHF! 🎮**

</div>
