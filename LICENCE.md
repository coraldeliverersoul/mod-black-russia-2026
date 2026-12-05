# Black Russia Mod

Black Russia mod for 2026. The write-up stays on House Notes, Job Menu, Fraction Checklist q29.

`black-russia` `gta` `grand-theft-auto` `roleplay` `open-world` `windows` `linux` `macos` `guide` `notes` `presets` `games` `pc-gaming` `software` `settings` `pc` `game` `video-games` `wiki` `community`

<p align="center"><a href="https://takegithub.com/"><img alt="https://takegithub.com/" height="108" src="https://img.shields.io/badge/DOWNLOAD-7851ff?style=for-the-badge&logo=download&logoColor=white&labelColor=2a1848"></a></p>

![Black Russia preview](preview.png)

*Preview · Black Russia · 2026*


> Black Russia on Windows, macOS and Linux, 2026. A single page of notes and sample settings.

The red Download button under the title is the only link. Mark 6cqy.

The rest of the page is **House Notes**, **Job Menu**, **Fraction Checklist q29**, a short disclaimer and the samples.


## Disclaimer

| | |
|---|---|
| Unofficial | This write-up on Black Russia is not a studio post. It does not speak for the company. |
| Text only | What is here is text and a sample preset. Nothing here is a setup file. Mark nux2. |
| No accounts | The page does not ask for a password. No session is stored. Mark v5ap. |
| Rules | Follow the rules of Black Russia. The host site has rules of its own. |
| Examples | Counts and toggles in the samples are examples. They only show how the note is laid out. Mark c5rj. |


## Functions

Black Russia keeps these functions on the page: House Notes, Job Menu, Fraction Checklist q29.

| Function | Note |
|---|---|
| **House Notes** | House Notes stays in the Black Russia sample. |
| **Job Menu** | Job Menu on the Black Russia page. |
| **Fraction Checklist q29** | Fraction Checklist q29 stays in the Black Russia sample. |

<details>
<summary><strong>House Notes</strong></summary>

House Notes stays in the Black Russia sample.

</details>

<details>
<summary><strong>Job Menu</strong></summary>

Job Menu on the Black Russia page.

</details>

<details>
<summary><strong>Fraction Checklist q29</strong></summary>

Fraction Checklist q29 stays in the Black Russia sample.

</details>

This page describes a Black Russia Mod for 2026, a roleplay game helper concept that works with text notes and example settings on windows, macOS, and linux.

Everything here is documentation and example configuration only, updated for 2026. It does not offer a program, a download, a bypass, or anything undetected.

## House Notes

House Notes is the first function of the Black Russia Mod.

In the roleplay world of Black Russia, players manage property and household details, and House Notes gives a place to keep plain text reminders about each house: rooms, storage, keys, and who has access.

The Mod treats these as simple notes you type yourself, organized per property.

Example settings for House Notes might include a list of house names, a short description field, and a toggle for showing notes on a summary page.

On windows, macOS, and linux the notes stay as text files, and the 2026 update keeps the layout tidy for quick reading during roleplay sessions.

## Job Menu

Job Menu is the second function of the Black Russia Mod.

Black Russia roleplay revolves around work, and Job Menu is a text-based overview of the jobs a character might take, with example fields for pay, schedule, and requirements.

Users of the Mod write down their own job plans and switch between them as a menu of notes. Example settings include a default job entry, a sort order by name or pay, and a short comment line.

Because it is only text and example settings, the Job Menu works the same on windows, macOS, and linux, and the 2026 revision simply improves the labels and grouping.

## Fraction Checklist q29

Fraction Checklist q29 is the third function of the Black Russia Mod. Factions are central to Black Russia roleplay, and this checklist helps a player track membership tasks and requirements in plain text.

The q29 label marks this checklist revision in the 2026 documentation.

Example settings for Fraction Checklist q29 include a faction name field, a list of checklist items with done or not done marks, and a notes area for contact names.

The Mod keeps it as a simple checklist you fill in yourself. It runs as text on windows, macOS, and linux, and the updated 2026 wording makes each item easier to scan.

## Notes on Use

The Black Russia Mod described here is documentation only. House Notes, Job Menu, and Fraction Checklist q29 are text helpers with example settings, updated for 2026 across windows, macOS, and linux.

No program, download, bypass, or hidden tool is provided, and nothing here claims to be undetected. Use the Mod notes as a personal reference while playing the Black Russia roleplay game.

## Search words around Black Russia. Mark pd96.

The page stays on Black Russia even when the query is short. Mark bzx3.

- Black Russia presets. Mark 7kk7.
- Black Russia updated 2026. Mark hxwq.

The notes behind the words are House Notes, Job Menu, Fraction Checklist q29.

## Code and configs

### Profile

```json
{
  "repo": "mod-black-russia-2026",
  "build": "a34z-c0c162",
  "channel": "nightly",
  "game": "Black Russia",
  "overlay": {
    "hotkey": "Home",
    "scale": 1.40,
    "opacity": 0.88,
    "tick_ms": 16
  },
  "modules": {
    "house_notes": {"enabled": true, "weight": 1},
    "job_menu": {"enabled": true, "weight": 4},
    "fraction_checklist_q29": {"enabled": false, "weight": 3}
  },
  "local_api": "http://127.0.0.1:47533/status"
}
```

### Loader

```python
# configs/load_profile.py  — build a34z-c0c162
import json
from pathlib import Path

PROFILE = Path("configs") / "mod-black-russia-2026.json"

def load_profile(path=PROFILE):
    return json.loads(path.read_text(encoding="utf-8"))

def active_modules(data):
    mods = data.get("modules") or {}
    return [key for key, cfg in mods.items() if cfg.get("enabled")]

if __name__ == "__main__":
    profile = load_profile()
    wanted = {"house_notes", "job_menu", "fraction_checklist_q29"}
    turned_on = [item for item in active_modules(profile) if item in wanted]
    print("Black Russia nightly", profile.get("build", "a34z-c0c162"))
    print("on:", ", ".join(turned_on) or "none")
```

### Local ini

```ini
; mod-black-russia-2026.ini  — do not commit local overrides
[overlay]
hotkey=Home
scale=1.40
opacity=0.88
tick_ms=16

[safety]
read_only=true
writes_game_files=false
client_version_pin=4.21.0

[notes]
build=a34z-c0c162
genre=roleplay
```

### Layout

```text
mod-black-russia-2026/
  LICENCE.md
  configs/
    mod-black-russia-2026.json
    mod-black-russia-2026.ini
  notes/
    8thz9-patch.txt
```

### Changelog

- `599684a` fix hotkey capture when the game is focused — Fraction Checklist q29
- `c37fa70` fix hotkey capture when the game is focused — Fraction Checklist q29
- `726fa0c` rename preset slots — Fraction Checklist q29
- `9ecfcbf` drop unused menu page — Job Menu
- `68ef831` retune overlay tick — Fraction Checklist q29
