<div align="center">

[![Open MPC Catalog](assets/open-mpc-catalog.png)](https://open-mpc.github.io/)

# Leirrhea

**Audio plugins, ports and tools for Akai MPC standalone.**
Free, open source, and built on the machines they run on.

[![Install guide](https://img.shields.io/badge/How%20to%20install-2b2f36?style=for-the-badge)](https://open-mpc.github.io/install.html)
[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-support-ffdd00?style=for-the-badge&logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/leirrhea)

[![Latest release](https://img.shields.io/github/v/release/leirrhea/mpc-lua-scripts?label=latest%20release&color=FF7A1A&style=for-the-badge&sort=semver)](https://github.com/leirrhea/mpc-lua-scripts/releases/latest)
[![Platforms](https://img.shields.io/badge/MPC%20OS%203.11%2B%20%C2%B7%20Windows%20x64%20%C2%B7%20MPC%20add--in-2C2C32?style=for-the-badge)](#scripts-tools--apps)
[![CI](https://img.shields.io/github/actions/workflow/status/leirrhea/leirrhea/ci.yml?branch=main&label=tests&style=for-the-badge)](https://github.com/leirrhea/leirrhea/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-2C2C32?style=for-the-badge)](#licence)

[**⬇&nbsp;Latest download**](https://github.com/leirrhea/mpc-lua-scripts/releases/latest) &nbsp;·&nbsp;
[**🛒&nbsp;Open MPC Catalog**](https://open-mpc.github.io/) &nbsp;·&nbsp;
[**🎛&nbsp;Plugins**](#plugins) &nbsp;·&nbsp;
[**🧩&nbsp;Scripts & tools**](#scripts-tools--apps) &nbsp;·&nbsp;
[**☕&nbsp;Support**](#support)

</div>

---

## Plugins

MPC OS VST2 plugins for MPC One / One+ / Live / X / Key and Force, built with the
[OpenMPC](https://open-mpc.github.io/) tooling. Every plugin has a release page;
the Latest badge always shows the current version.

| | Plugin | What it is | Type | Latest |
|---|---|---|---|---|
| [![Baglama+](assets/baglama-plus.png)](https://github.com/leirrhea/mpc-vst-banglama) | **[Baglama+](https://github.com/leirrhea/mpc-vst-banglama)** | MPC port of Safwan Matni's Baglama+ with AEU 53-TET makam scales, tremolo, reverb, tone shaping and presets | instrument | [![release](https://img.shields.io/github/v/release/leirrhea/mpc-vst-banglama?include_prereleases&label=&color=2b2f36&labelColor=2b2f36)](https://github.com/leirrhea/mpc-vst-banglama/releases/latest) |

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

## Scripts, tools & apps

| | App / script | What it is | Platform | Latest |
|---|---|---|---|---|
| [![MPC Virtual Controller](assets/virtual-controller.png)](https://github.com/leirrhea/mpc-virtual-controller) | **[MPC Virtual Controller](https://github.com/leirrhea/mpc-virtual-controller)** | Windows desktop remote for MPC One/One+: live screen and touch, hardware buttons, pads with LED colours, Q-Link knobs/dial with rotation feedback, button LEDs, 5 panel skins and a widescreen Expander layout | Windows exe | [![release](https://img.shields.io/github/v/release/leirrhea/mpc-virtual-controller?include_prereleases&label=&color=2b2f36&labelColor=2b2f36)](https://github.com/leirrhea/mpc-virtual-controller/releases/latest) |
| [![MPC Crossfader A/B](assets/crossfader.png)](https://github.com/leirrhea/mpc-crossfader) | **[MPC Crossfader A/B](https://github.com/leirrhea/mpc-crossfader)** ([generator](https://leirrhea.github.io/mpc-crossfader/)) | Browser generator + MPC OS 3.11 controller script (`mvcTouchfader.lua`) that maps any MIDI channel/CC and input port to the Project Crossfader (Crossfader 1, A/B) on MPC hardware without a Touch Strip or Force crossfader; pick a channel/CC and download the `.lua`/`.ini` | Web + MPC script | [![generator](https://img.shields.io/badge/generator-open-e83657?style=flat-square&labelColor=2b2f36)](https://leirrhea.github.io/mpc-crossfader/) |
| [![MPC USB ASIO](assets/usb-audio.png)](https://github.com/leirrhea/mpc-usb-audio) | **[MPC USB ASIO](https://github.com/leirrhea/mpc-usb-audio)** | Windows ASIO driver + MPC USB audio add-in: 32 inputs / 6 outputs at 44.1 kHz over USB Audio 2.0, no controller app or SSH; verified on MPC One+ (MPC OS 3.11) | Windows ASIO + MPC add-in | [![release](https://img.shields.io/github/v/release/leirrhea/mpc-usb-audio?include_prereleases&label=&color=2b2f36&labelColor=2b2f36)](https://github.com/leirrhea/mpc-usb-audio/releases/latest) |
| [![MPC Control Map](assets/control-map.png)](https://github.com/leirrhea/mpc-control-map) | **[MPC Control Map](https://github.com/leirrhea/mpc-control-map)** | Non-VST2 mode-menu launcher app for MPC OS 3.11: maps any MIDI channel/CC and input port to the Project Crossfader A/B and Q-Links 1-16 at the same time, with LEARN, live CC monitor and saved app presets | MPC launcher app | [![release](https://img.shields.io/github/v/release/leirrhea/mpc-control-map?include_prereleases&label=&color=2b2f36&labelColor=2b2f36)](https://github.com/leirrhea/mpc-control-map/releases/latest) |
| [![DupeTrack](assets/dupetrack.png)](https://github.com/leirrhea/mpc-lua-scripts) | **[DupeTrack](https://github.com/leirrhea/mpc-lua-scripts)** | MPC OS 3.11+ Lua script: MPC's own Duplicate Track also copies the track's MIDI (notes, automation, clip data) and event-mutes the duplicate (orange MIDI icon) across Track Mute groups A-H (T01-T128) | MPC OS 3.11+ script | [![release](https://img.shields.io/github/v/release/leirrhea/mpc-lua-scripts?include_prereleases&label=&color=2b2f36&labelColor=2b2f36)](https://github.com/leirrhea/mpc-lua-scripts/releases/latest) |

Requirements:

- **MPC Virtual Controller** needs the free [mpc-addin-remote](https://github.com/jacob-sabella/mpc-addin-remote)
  add-in and SSH on the MPC; the standalone exe needs no Python or MPC desktop software.
- **MPC Crossfader A/B**: the browser generator needs no add-in; the downloaded controller script needs
  MPC OS 3.11+ with **Unverified Controller Scripts** enabled and a MIDI controller/port seen by the MPC.
- **MPC USB ASIO** needs Windows plus the MPC USB audio add-in on MPC OS 3.11 (the SSH installer builds and
  installs it); no `mpc-addin-remote` is needed for the audio driver or add-in.
- **MPC Control Map** needs MPC OS 3.11, the Launchers enhancement and the Open MPC Plugin Manager's
  display shim (`openmpc-pm-shim.so`).
- **DupeTrack** needs MPC OS 3.11+ with **Unverified Controller Scripts** enabled; no add-in or SSH is needed
  on the MPC.

## Licence

Project code is MIT unless a project's README says otherwise; third-party components keep their own licences
(see the project repositories and Credits below).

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
