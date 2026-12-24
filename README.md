<div align="center">

<img src="previews/banner.gif" width="720" alt="Seven of the runners playing side by side">

# RunCat Rhythm Arcade

**Twenty rhythm game controllers that play themselves in your macOS menu bar.**

[![RunCat Neo](https://img.shields.io/badge/RunCat_Neo-App_Store-0D96F6?logo=appstore&logoColor=white)](https://apps.apple.com/us/app/runcat-neo/id6757801838)
[![Runner Gallery](https://img.shields.io/badge/Runner_Gallery-more_runners-FF9F0A)](https://runcat-dev.github.io/RunnerGallery/)
![macOS 26 or later](https://img.shields.io/badge/macOS-26%2B-5E5CE6?logo=apple&logoColor=white)
![20 runners](https://img.shields.io/badge/runners-20-34C759)
![Monochrome](https://img.shields.io/badge/style-monochrome-8E8E93)

[Runners](#runners) · [Install](#install) · [Build](#build) · [Add a runner](#add-a-runner)

</div>

[RunCat Neo](https://github.com/runcat-dev/RunCatNeo) puts a small animation in the macOS menu bar that follows how busy your CPU is. These are custom runners for it. All of them are monochrome, so they match the light and dark menu bar.

## Runners

| Preview | Runner | Motion | Download |
| --- | --- | --- | --- |
| <img src="previews/iidx.gif" height="48" alt="beatmania IIDX runner"> | **beatmania IIDX** | Keys climb 1 to 7 and back while the turntable is scratched without a break | [iidx.zip](zips/iidx.zip) |
| <img src="previews/popn.gif" height="48" alt="pop'n music runner"> | **pop'n music** | Buttons run from 1 to 9 and back | [popn.zip](zips/popn.zip) |
| <img src="previews/sdvx.gif" height="48" alt="SOUND VOLTEX runner"> | **SOUND VOLTEX** | Knobs flick in turn over BT and FX hits | [sdvx.zip](zips/sdvx.zip) |
| <img src="previews/jubeat.gif" height="48" alt="jubeat runner"> | **jubeat** | Cat paws hop across the panels | [jubeat.zip](zips/jubeat.zip) |
| <img src="previews/gf.gif" height="48" alt="GuitarFreaks runner"> | **GuitarFreaks** | Frets change under steady picking, then the neck lifts | [gf.zip](zips/gf.zip) |
| <img src="previews/dm.gif" height="48" alt="DrumMania runner"> | **DrumMania** | Hi-hat, snare and pedals build to a tom roll and a cymbal | [dm.zip](zips/dm.zip) |
| <img src="previews/ddr.gif" height="48" alt="DanceDanceRevolution runner"> | **DanceDanceRevolution** | ↑ ↑ ↓ ↓ ← → ← → | [ddr.zip](zips/ddr.zip) |
| <img src="previews/nostalgia.gif" height="48" alt="NOSTALGIA runner"> | **NOSTALGIA** | Twinkle, Twinkle, Little Star | [nostalgia.zip](zips/nostalgia.zip) |
| <img src="previews/museca.gif" height="48" alt="MÚSECA runner"> | **MÚSECA** | Spinners are pushed, whirl once and coast to a stop | [museca.zip](zips/museca.zip) |
| <img src="previews/polaris.gif" height="48" alt="Polaris Chord runner"> | **Polaris Chord** | Faders slide while the keys sweep outwards | [polaris.zip](zips/polaris.zip) |
| <img src="previews/dancerush.gif" height="48" alt="DANCERUSH STARDOM runner"> | **DANCERUSH STARDOM** | The running man over a lit floor | [dancerush.zip](zips/dancerush.zip) |
| <img src="previews/reflec.gif" height="48" alt="REFLEC BEAT runner"> | **REFLEC BEAT** | Two objects rally off the walls and the judgement line | [reflec.zip](zips/reflec.zip) |
| <img src="previews/ongeki.gif" height="48" alt="O.N.G.E.K.I. runner"> | **O.N.G.E.K.I.** | The lever sways over buttons and wall hits | [ongeki.zip](zips/ongeki.zip) |
| <img src="previews/chunithm.gif" height="48" alt="CHUNITHM runner"> | **CHUNITHM** | Slides cross the keys and end in an AIR | [chunithm.zip](zips/chunithm.zip) |
| <img src="previews/maimai.gif" height="48" alt="maimai DX runner"> | **maimai DX** | Notes land on the eight buttons, one after another | [maimai.zip](zips/maimai.zip) |
| <img src="previews/taiko.gif" height="48" alt="Taiko no Tatsujin runner"> | **Taiko no Tatsujin** | Don don ka, don don ka, big don | [taiko.zip](zips/taiko.zip) |
| <img src="previews/ez2.gif" height="48" alt="EZ2DJ / EZ2AC runner"> | **EZ2DJ / EZ2AC** | The turntable coasts while keys turn into chords | [ez2.zip](zips/ez2.zip) |
| <img src="previews/pump.gif" height="48" alt="PUMP IT UP runner"> | **PUMP IT UP** | ↙ ↖ □ ↗ ↘ ↗ □ ↖ ↙, the FULL MODE command | [pump.zip](zips/pump.zip) |
| <img src="previews/technika.gif" height="48" alt="DJMAX TECHNIKA runner"> | **DJMAX TECHNIKA** | The timeline sweeps both rows and pops the notes | [technika.zip](zips/technika.zip) |
| <img src="previews/wacca.gif" height="48" alt="WACCA runner"> | **WACCA** | The big spin: a hold spirals out and the ring is chased around | [wacca.zip](zips/wacca.zip) |

## Install

1. Get RunCat Neo from the [App Store](https://apps.apple.com/us/app/runcat-neo/id6757801838), or with Homebrew:

   ```sh
   brew install --cask runcat-neo
   ```

2. Download a ZIP from the table above.
3. In the RunCat Neo settings, open the Runner tab.
4. Click the arrow next to **Add Custom Runner** and choose **Import from ZIP**.

> [!TIP]
> Keep the ZIP packed. If Safari unpacks it for you, turn off **Open "safe" files after downloading** in its General settings.

## Build

Requires [uv](https://docs.astral.sh/uv/).

```sh
uv run build.py
```

This redraws every runner and rewrites `zips/` and `previews/`.

- `runners.py`: one drawing function per controller, plus its title, width and frame count
- `kit.py`: the canvas, easing and shape helpers
- `build.py`: checks the RunCat Neo limits and writes the files

## Add a runner

Write a function `(canvas, t, count)` that draws frame `t`, then add it to `RUNNERS`. The build enforces the first rule below. The others keep a runner sharp in the menu bar.

- 36 px high, 10 to 100 px wide, up to 30 frames
- Lines and gaps of at least 2 px
- Still parts on whole pixels
- Outlined at rest, filled when hit
