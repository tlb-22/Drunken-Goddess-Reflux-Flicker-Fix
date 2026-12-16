# Drunken Goddess Reflux Flicker Fix

<p align="center">
  <strong>English</strong> ·
  <a href="README.zh-Hans.md">简体中文</a>
</p>

When playing [Drunken Goddess Reflux](https://store.steampowered.com/app/4150720/) in **VMware Fusion**, the screen may flash black after you select a glass while waiting for the toast. This patch fixes that issue.

This unofficial patch generator runs offline in your browser and leaves the original game files and saves untouched.

- **Supported game version** — Steam for Windows, build 27263398 only.
- **Tested on** — Windows 11 ARM running in VMware Fusion 26.0.0 on an Apple silicon Mac with macOS 27.2.1.

## Installation

1. Download this repository via **Code → Download ZIP** and extract it. Open `index.html` in Edge or Chrome.
2. Close the game. In your Steam library, right-click the game and select **Manage → Browse local files**. Open `PUKEY_GODDESS_SHOT_TRICK\Content\Paks`.
3. In the browser, select `PUKEY_GODDESS_SHOT_TRICK-Windows.ucas` from that folder. Once verification finishes, click **Download patch ZIP**.
4. Extract all three files directly into `Paks`. Back up any files with the same names first. Start the game.

To uninstall the patch or before updating the game, move these three files out of `Paks`:

- `ZZ_WaitLayer_10_P.pak`
- `ZZ_WaitLayer_10_P.utoc`
- `ZZ_WaitLayer_10_P.ucas`

## How It Works

The animation before the toast alternates between texture layers 0 and 1, but only layer 0 exists. On VMware, sampling layer 1 can return black. The patch maps both frames to layer 0 with `[0, 0]`, preserving the original artwork and timing.

The generator reads the required data from your local copy of the game.

<details>
<summary>Building the decoder</summary>

The generator in `index.html` includes a WebAssembly decoder based on [oozextract](https://github.com/lvlvllvlvllvlvl/oozextract). To rebuild it, install Rust with the `wasm32-unknown-unknown` target and run `python3 decoder/rebuild.py` from the repository root. Players can skip this step.

</details>
