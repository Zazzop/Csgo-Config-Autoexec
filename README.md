# Zazzop CS2 Competitive Config

My old CS:GO autoexec, converted to Counter-Strike 2. It loads the crosshair and viewmodel of the HLTV 2025 Top 10 players with a single key.

## Installation

### 1. Download the files
On this page, click **Code > Download ZIP** and extract it.

### 2. Find your cfg folder
In Steam, **right-click Counter-Strike 2 > Manage > Browse local files**, then open `game\csgo\cfg`. The path is usually:

```
C:\Program Files (x86)\Steam\steamapps\common\Counter-Strike Global Offensive\game\csgo\cfg
```

### 3. Copy the files
> If the folder already has an `autoexec.cfg`, rename it to `autoexec_backup.cfg` first.

Copy all the downloaded `.cfg` files into this folder.

### 4. Add the launch option
In Steam, **right-click Counter-Strike 2 > Properties > Launch Options**:

```
-console -novid +exec autoexec.cfg
```

### 5. Check that it works
Start the game and open the console with `~`. You should see `Zazzop CS2 autoexec loaded`. If you don't, type `exec autoexec` in the console.

If the console does not open: **Settings > Game > Enable Developer Console: Yes**.

## Key Bindings

### Crosshair and viewmodel

| Key | Rank | Player | Team | Share code |
|-----|------|--------|------|------------|
| F1 | - | Zazzop (mine) | - | - |
| F2 | 1 | ZywOo | Vitality | `CS8OnDnEM6wxb399PxBaMStOMrBFfwGz3yicDNDndzZowM` |
| F3 | 2 | donk | Spirit | `CSaTx2C7rk3mOaxNSNh9JCskMX8vAD6rEaEUnC83qusjsb` |
| F4 | 3 | ropz | Vitality | `CSUxjvBKxbaTKG5sfdufqzDvzeAiaTuveQmT6XFOvWmvAc` |
| F5 | 4 | m0NESY | Falcons | `CSAEKdatyxyWi78fN5TjTKEMyJ3P59VHNqrVAW7yuKT4PF` |
| F6 | 5 | sh1ro | Spirit | `CSBxKrcaLUVjhUmOKLuKNiNL9ZnKVo475iaKFOGKEDDO3Z` |
| F7 | 6 | molodoy | FURIA | `CSh6cDwObZ4jahyG8EJtLvFxpLssOsqXkt4KnrpqoGCySZ` |
| F8 | 7 | flameZ | Vitality | `CSCTWJSVydL9ecJ292AFNuNd7tj4qfJTDzV34iQqryCjhj` |
| F9 | 8 | frozen | FaZe | - |
| F10 | 9 | KSCERATO | FURIA | `CSpKpvH5JUnPNt2xCxniRnQhkVQTGnrJSpcBbemTVzZYqk` |
| F11 | 10 | Spinx | MOUZ | `CSqvLJtn4UrvzStpGJP9PjwVCYhsA44tkbwDWbeiLZKGhF` |

If you only want a crosshair, import its share code under **Settings > Game > Crosshair**.

### Gameplay keys

| Key | Action |
|-----|--------|
| Mouse wheel down | Jump |
| Mouse wheel up | Previous weapon |
| Mouse4 | Switch hands |
| Mouse5 | Flashbang |
| V | Voice chat |
| H | Change game volume |
| K / L / O / P | Viewmodel presets |

## Customization

Open `autoexec.cfg` with Notepad. The lines you are most likely to change:

| Line | Meaning |
|------|---------|
| `sensitivity 2.0` | Mouse sensitivity |
| `fps_max 300` | FPS limit (`0` = unlimited) |
| `volume 0.5` | Game volume |
| `bind "mouse5" "slot7"` | Key binding |

Your own crosshair is in `my_crosshair.cfg`. After saving, type `exec autoexec` in the console.

## Recommended Settings (set manually)

- **Video:** 1024x768 (4:3), highest refresh rate, V-Sync off
- **Mouse:** 400 DPI, 1000 Hz, Windows pointer speed 6/11

## Troubleshooting

| Problem | Solution |
|---------|----------|
| Settings do not load | Make sure the file is not named `autoexec.cfg.txt` and is inside `game\csgo\cfg` |
| Console shows `Unknown command` | A CS2 update may have removed the command; delete that line |
| F keys do not work | On a laptop, try them together with `Fn` |

## About the Data

- Ranking: [HLTV Top 20 players of 2025](https://www.hltv.org/news/43492/top-20-players-of-2025-introduction)
- Player settings: [TinyBoost](https://tinyboost.app/configs/players) and [ProSettings](https://prosettings.net/), as of 8 December 2026. Players change their settings often.
- Where the sources disagree, there is a note at the top of the matching `pro_*.cfg` file.
- The crosshair commands follow the September 2026 system and were compiled from third-party guides. This config has not been tested in game yet.

## Changes from the CS:GO Version

- Removed the jumpthrow bind: CS2 ignores binds that combine jump and attack on official servers.
- Removed `r_cleardecals` from the movement keys.
- Removed the network (`cl_interp`, `cl_updaterate`, `cl_cmdrate`), weapon bob and `cl_righthand` commands, which no longer work in CS2.
- Removed `config.cfg` and `video.txt`, which were CS:GO files.
- Removed some other old lines that were minor or could not be verified for CS2.
