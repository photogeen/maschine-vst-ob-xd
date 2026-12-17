# OB-Xd for Maschine+

A CreativeCave port of [saustin2010’s OB-Xd for MPC](https://github.com/saustin2010/mpc-vst-obxd), adapted for **standalone Maschine+** with two displays, eight touch-sensitive encoders and ten interactive PANEL pages. The [original OB-Xd engine](https://github.com/reales/OB-Xd) models the Oberheim OB-X.

[Download the SD ZIP · 0.1.0](https://github.com/photogeen/maschine-vst-ob-xd/releases/download/v0.1.0/OB-Xd-0.1.0-MaschinePlus.zip) · [CreativeCave instruments](https://photogeen.github.io/creativecave-plugins/) · [Open MPC listing](https://open-mpc.github.io/p/obxd.html)

![PLAY with bank A and the first factory patch](screens/preview-1.png)

## Playing OB-Xd

Load a factory patch, set the voice count from one to eight and dial in unison spread or portamento. Each voice has two oscillators with pulse width, sync and cross-modulation. Mix in noise, sweep the multimode filter and shape the loudness and filter envelopes independently. On STEREO you can place each voice individually across the stereo field.

Touch **BANK** or **PATCH** on PLAY to open the scrolling list. Turn the encoder to select and release to close. SHIFT gives slower selection. Factory A holds the first 64 programs and Factory B the next 64. Both banks are built in. Version 0.1.0 has no browser for external FXB banks.

![Oscillator controls and switch LEDs](screens/preview-3.png)
![Filter panel](screens/preview-5.png)
![Voice panorama](screens/preview-10.png)

## Installation

For NativeOS 2.4 with Maschine 3.7.3, Linux x86-64 VST3. Save your project and back up your SD card first.

1. Unzip the release. Merge **Native Instruments** into the SD root, keeping existing files. On macOS, use Merge or copy the contents manually.
2. Enable **Settings → System → Advanced → Custom VSTs** and select **RESCAN**. In the first Sound slot choose **Instrument → VST3 → CreativeCave → OB-Xd**. Standard controls work now.
3. For PANEL, update earlier CreativeCave installations using **this ZIP’s Setup.html**. Choose **Custom Resources → EXPORT** and select the exported **Built-in/3.7.3** directory in the offline setup. If you have MINI-JV, select your existing **catalog.tsv** too, to retain patch names.
4. Merge the generated private ZIP’s contents onto the card. Other custom overlays may require a manual merge. Enable **Custom Resources → RELOAD**, then press button **4** in plug-in view.

![Small panel preview and wide instrument artwork](screens/overview.png)

## Panel map

Use the page arrows to step through all ten pages. On grouped buttons, press again to switch between the two pages. Button 1 goes back.

| Button | Pages | Controls |
| --- | --- | --- |
| 2 | [Play](screens/preview-1.png) | Bank, patch, volume, tuning, voices, unison, spread and glide |
| 3 | [Control](screens/preview-2.png) | Keyboard and performance controls |
| 4 | [Oscillators](screens/preview-3.png) / [Shape](screens/preview-4.png) | Oscillator tuning, levels, waveforms and interaction |
| 5 | [Filter](screens/preview-5.png) | Cutoff, resonance and filter modes |
| 6 | [Envelopes](screens/preview-6.png) | Loudness and filter ADSR |
| 7 | [LFO](screens/preview-7.png) / [Routing](screens/preview-8.png) | Modulation sources and destinations |
| 8 | [Voice](screens/preview-9.png) / [Stereo](screens/preview-10.png) | Variation and eight pan controls |

Screen previews are rendered from the panel assets. The wide view uses an AI-generated illustration inspired by the original hardware. The separate on-device probe checked 80 parameters, 128 program changes and stereo output at 44.1, 48, 88.2 and 96 kHz. Panel navigation and encoder movement were tested with simulated controller events.

## Source and build

Run `sh build.sh` with Python 3, Zig, Rust/Cargo and the Rust target `x86_64-unknown-linux-gnu`. The script regenerates parameter tables and builds the bundle under `SD/Native Instruments/VST`. The test host is in `examples/probe.rs`. To regenerate the artwork, run `python3 graphics.py` with Pillow and ImageMagick 7. The [shared PANEL and offline installer](https://github.com/photogeen/creativecave-plugins) include the Lua controller logic and stylesheet. The ZIP includes the corresponding synth source.

## Credits and licensing

Thank you to Filatov Vadim (2DaT), [reales](https://github.com/reales/OB-Xd), [Charles Vestal](https://github.com/charlesvestal/schwung-obxd), [saustin2010](https://github.com/saustin2010/mpc-vst-obxd) and [sd88me](https://github.com/sd88me/mpc-vst-plugins) for the synth and ports that made this possible.

- [MPC source snapshot](https://github.com/saustin2010/mpc-vst-obxd/tree/bf22770a20023e0c499ae45e566bd1f0c9d1924f) supplies the DSP and parameter definitions. [Upstream changes](upstream/VENDORED.md) describe the MPC work. CreativeCave added the VST3 wrapper, C++ bridge, embedded [factory bank](https://github.com/charlesvestal/schwung-obxd/tree/9ad0ad1adb7b057820e6836ab65b66b636567c7f), controller mapping, panel and graphics in December 2026.
- [GPL-3.0](LICENSE) follows the [OB-Xd repository](https://github.com/reales/OB-Xd/blob/f1fcdd51eabcb7855cdd90818611cd7e357c359c/README.md) and MPC module declaration. Some older engine headers also mention [GPL version 2](licenses/GPL-2.0.txt). Their original notices are preserved.
- See [VST3 bindings](VST3-RS-LICENSE), [third-party notices](licenses/) and [Jost font licence](artwork/OFL.txt). Independent community project. All trademarks belong to their owners.
