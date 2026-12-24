<div align="center">

# Leirrhea

**Audio plugins, ports and tools for Akai MPC standalone.**
Free, open source, and built on the machines they run on.

[![MPC plugin store](https://img.shields.io/badge/MPC%20plugin%20store-browse-ff6a00?style=for-the-badge)](https://open-mpc.github.io/)
[![Install guide](https://img.shields.io/badge/How%20to%20install-2b2f36?style=for-the-badge)](https://open-mpc.github.io/install.html)
[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-support-ffdd00?style=for-the-badge&logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/leirrhea)

[Plugins](#plugins) · [Tools & apps](#tools--apps) · [Credits](#credits) · [Support](#support)

</div>

---

## Plugins

MPC OS VST2 plugins for MPC One / One+ / Live / X / Key and Force, built with the
[OpenMPC](https://open-mpc.github.io/) tooling. Every plugin has a release page;
the Latest badge always shows the current version.

| | Plugin | What it is | Type | Latest |
|---|---|---|---|---|
| <a href="https://github.com/leirrhea/mpc-vst-banglama"><img src="https://raw.githubusercontent.com/leirrhea/mpc-vst-banglama/main/art/tile.png" width="120" alt="Baglama+"></a> | **[Baglama+](https://github.com/leirrhea/mpc-vst-banglama)** | MPC port of Safwan Matni's Baglama+ with AEU 53-TET makam scales, tremolo, reverb, tone shaping and presets | instrument | [![release](https://img.shields.io/github/v/release/leirrhea/mpc-vst-banglama?include_prereleases&label=&color=2b2f36&labelColor=2b2f36)](https://github.com/leirrhea/mpc-vst-banglama/releases/latest) |

### Baglama+ highlights

- 12 quarter-tone note switches (-50c), ADSR, output level and pitch-bend range,
  plus Makam, Tremolo Rate/Depth, Reverb Mix/Size, Body and Bright.
- 14 makam scales anchored at their tonic; white keys play the seven degrees,
  black keys snap to the scale, and the scale is tuned at comma positions.
- Six original SoundFont samples through an 8-tap Hann-windowed-sinc
  interpolator, continuous-phase tremolo, stereo reverb and tone shelves.
- 8 `Sound: ...` presets in the MPC PRESET menu that set every Q-Link except
  Makam (leaving the selected makam untouched), and a `BAGLAMA+` touchscreen skin.
- Builds for **Gen1 (armv7)** and **Gen2 (aarch64)** in one portable plugin
  folder (verified on MPC One+ Gen1; the Gen2 aarch64 build is untested).

More MPC ports of [Safwan Matni](https://plugins4free.com/dev/14)'s freeware
instruments are planned, with his permission (he kindly allows his VST plugins
to be ported for people to make music with).

## Tools & apps

| | App | What it is | Platform | Latest |
|---|---|---|---|---|
| <a href="https://github.com/leirrhea/mpc-virtual-controller"><img src="https://raw.githubusercontent.com/leirrhea/mpc-virtual-controller/main/mpc_icon.png" width="96" alt="MPC Virtual Controller"></a> | **[MPC Virtual Controller](https://github.com/leirrhea/mpc-virtual-controller)** | Windows desktop remote for MPC One/One+: live screen and touch, hardware buttons, pads with LED colours, Q-Link knobs/dial with rotation feedback, button LEDs, 5 panel skins and a widescreen Expander layout | Windows exe | [![release](https://img.shields.io/github/v/release/leirrhea/mpc-virtual-controller?include_prereleases&label=&color=2b2f36&labelColor=2b2f36)](https://github.com/leirrhea/mpc-virtual-controller/releases/latest) |
| <a href="https://github.com/leirrhea/mpc-crossfader"><img src="https://raw.githubusercontent.com/leirrhea/mpc-crossfader/main/docs/icon.png" width="96" alt="MPC Crossfader A/B"></a> | **[MPC Crossfader A/B](https://github.com/leirrhea/mpc-crossfader)** ([generator](https://leirrhea.github.io/mpc-crossfader/)) | Browser generator + MPC OS 3.11 controller script (`mvcTouchfader.lua`) that maps any MIDI channel/CC and input port to the Project Crossfader (Crossfader 1, A/B) on MPC hardware without a Touch Strip or Force crossfader; pick a channel/CC and download the `.lua`/`.ini` | Web + MPC script | [![generator](https://img.shields.io/badge/generator-open-e83657?style=flat-square&labelColor=2b2f36)](https://leirrhea.github.io/mpc-crossfader/) |

Requires the free [mpc-addin-remote](https://github.com/jacob-sabella/mpc-addin-remote)
add-in and SSH on the MPC; the standalone exe needs no Python or MPC desktop software.
The Crossfader A/B generator runs in the browser; the downloaded controller script needs
MPC OS 3.11+ with **Unverified Controller Scripts** enabled and a MIDI controller/port seen
by the MPC → **no mpc-addin-remote required** (that add-in is only for MPC Virtual Controller).

## Credits

- **Baglama+** original instrument, sound design and samples:
  **Safwan Matni** (c) 2003, used and ported with permission. Free to share for
  making music - keep the credit to him.
- Build tooling, VST2 wrapper, skin renderer and release tooling:
  [open-mpc/mpc-vst-plugins](https://github.com/open-mpc/mpc-vst-plugins)
  (MIT, (c) 2026 sd88me and OpenMPC contributors).
- Akai MPC Plugin SDK folder format:
  [inmusic-software/mpc-plugin-builder-sdk](https://github.com/inmusic-software/mpc-plugin-builder-sdk)
  (MIT) and the public [MPC SDK](https://github.com/inmusic-software/mpc-sdk) docs.
- Reverse-engineering tools used for the port (not distributed): Ghidra (NSA,
  Apache-2.0), REA (morluto/rea, MIT), pefile, capstone.
- **mpc-addin-remote** by jacob-sabella (MIT) - the on-device add-in used by the
  MPC Virtual Controller for the control API and live screen stream.

## Support

If these plugins and tools are useful to you, you can buy me a coffee:

[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-leirrhea-ffdd00?style=for-the-badge&logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/leirrhea)

*Unofficial projects; not affiliated with or endorsed by Akai Professional / inMusic.*
