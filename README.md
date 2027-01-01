# Tokyo Xtreme Racer 3

**[Download the Windows x64 EXE](https://github.com/PipeKnight/tokyo-xtreme-racer-3/releases/download/v1.0.5/TXR3Recomp-Windows-x64.exe)** · [Easy Setup ZIP](https://github.com/PipeKnight/tokyo-xtreme-racer-3/releases/download/v1.0.5/TXR3Recomp-v1.0.5-Windows-x64.zip) · [v1.0.5 release notes](https://github.com/PipeKnight/tokyo-xtreme-racer-3/releases/tag/v1.0.5)

Prepare a native runner from your own PlayStation 2 disc with [ps2-native-recomp](https://github.com/exoteric33/ps2-native-recomp/tree/157e1781de61c1b338986a8f6350024838c048f1). The launcher, patches and tests build on the R: Racing Evolution and WRC projects. Keep the game, generated code, cache, logs and memory cards in ignored local storage.

## Changes in v1.0.5

[Release files](https://github.com/PipeKnight/tokyo-xtreme-racer-3/releases/tag/v1.0.5)

**No more compiling while you drive.** The game moves its graphics work through many small programs. Until now many of them were compiled only when the game first needed them, often in the middle of a race. Setup now finds them on your disc and compiles them beforehand, 264 on the American disc used for the tests. That takes a few minutes more. If setup cannot prepare every program, it says so and goes on, and the game compiles the rest while you play.

**A failed preparation no longer holds up every start.** If the step that plays the start of the game unseen failed or was interrupted, the game tried it again before every start, for up to 20 minutes. Now it starts at once and compiles the rest while you play. Running the setup again repeats the step. Starts from RecompLauncher were not affected.

**A clearer picture at every resolution.** The game draws two kinds of pictures in turn, and every second one sits half a line lower. The window laid them on top of each other at the same height, so edges and letters were double, even at 6x. What moved was visible twice. Now each picture sits where it belongs, and only what stands still is mixed.

**Auto keeps its higher resolution through the first minutes.** While programs are being compiled, the game is slow for another reason than the graphics card. **Auto (2x to 1x)** took that for a slow card, went down to 1x and stayed there until you closed the game. Such moments no longer count.

**The log says what a slow second was spent on.** If the game still stutters, please send the log from the `logs` folder. It names the disc, the graphics card, the compiler or the processor for each slow second.

**Not tried: the Japanese editions.** I do not have them, so the new setup step and the picture were tested with the American disc.

Setup builds the game once more after this update, so keep the disc image at hand. Your memory card, keys and settings stay.

## Changes in v1.0.4

**Distant street lamps have their glow again.** In Tokyo the far ones had only a tiny dot or nothing, in Nagoya and Osaka they were clouds of yellow specks. Distant gantries are open lattices again instead of solid beams. The game looked for the smaller versions of these textures in the wrong place. A player reported it with pictures from three cities. Thank you!

**Buildings are lit correctly, and torn shapes and flashes have lost their cause.** The light on some building fronts was wrong. The drawing data left the PS2's vector unit one step too early. Earlier versions hid the results with four workarounds: black pictures in the chase view next to a rival, bright seams, and green or purple flashes in a wide picture. They are out or off now.

**Display settings in the game.** Press **F1** and choose **Display settings**: full screen, window size, VSync, less input lag and a line with the speed. Your choice is kept in `keys.ini`. A choice in RecompLauncher or on the command line wins, and its line in the menu is then locked. Less input lag needs a computer with some speed to spare.

**On Windows, setup says how far a download is.** It shows the megabytes every five seconds, names the check of the build tools and says at the start how long the first setup usually takes. A slow connection looked like a program that hangs.

**Setup works in folders with square brackets,** such as `Games [PS2]`. It used to stop because it found no compiler.

**On Linux and macOS, closing the game now ends its compilers too.** The game translates some code while you play. If you closed it at such a moment, the compilers went on for a while and slowed down the computer.

**On Linux, setup deletes the old build tools** once the new ones are in place. They used to stay, about 1.5 GB each time setup had to install them again, for example after you moved the data folder.

Setup builds the game once more after this update, so keep the disc image at hand. Your memory card, keys and settings stay.

## Changes in v1.0.3

[Release files](https://github.com/PipeKnight/tokyo-xtreme-racer-3/releases/tag/v1.0.3)

**Setup works with an EXE from the browser.** Windows marks files that a browser saved. With such an EXE the setup stopped at the build tools with a message about a "network location". This affected v0.1.21 to v1.0.2. It works now, and you do not need to unblock the file.

**A virus scanner no longer ends the setup** when it looks at new build tools for a moment. Setup tries for up to ten seconds to put them in place.

**A second start no longer takes the memory card away.** Whoever started the game again while it was already running got a second window. That window had no memory card, so nothing played there could be saved. Now the second start says that the game is already running.

**Setup shows how far it is in its last long step.** It plays the start of the game unseen and stood at 90 % the whole time. Now it names the picture it has reached.

**On Windows, ending the program ends everything with it.** Whoever ended only the EXE in the Task Manager left the setup or the game running in the background. Now they end together with it.

On Windows, when Direct3D 12 uses the older FXC shader compiler, startup now skips shaders for unused resolutions. Switching to another scale manually for the first time may take longer. Auto still prepares its fallback to 1×. DXC, Vulkan and Metal keep their existing behavior.

Setup builds the game once more after this update, so keep the disc image at hand. Your memory card, keys and settings stay.

## Changes in v1.0.2

[Release files](https://github.com/PipeKnight/tokyo-xtreme-racer-3/releases/tag/v1.0.2)

**The game starts from RecompLauncher on every Windows PC.** On some it stopped after a finished setup with "Windows direct launch failed. [WinError 50] The request is not supported". The mistake was in this program, not in RecompLauncher: it closed its console and still handed on the input of it, which Windows can refuse. The game does not use that input any more.

**An interrupted setup now recovers.** If setup was closed while it unpacked the graphics library, half of the library stayed behind. Every later setup took it for complete, and the game could not be built. Setup now unpacks each library into a temporary folder and moves it into place only when it is complete. It also replaces a half-unpacked library that an earlier version left behind. I tested this on a real Windows with my Tokyo Xtreme Racer Drift 2 port, which has the same setup.

**Setup shows what it is doing.** The progress used to stay at one number while the game was built. Now each build tool, each library and the steps of the build have their own line. The first setup can still take long on a slow processor.

**Setup asks less of small computers.** It starts at most one compiler for each thread of the processor, and fewer when there is little memory. Before, it started up to eight on most computers. Set `PS2_JOBS` to choose the number yourself on Linux.

**Setup keeps the three libraries it downloads** in `cache/setup/downloads`, so a later update does not load them again. It checks them each time before it uses them.

**The game starts without a usable sound driver.** It used to quit at once. Now it plays without sound and says so in the log. Without sound, the game keeps its own speed. Both parts come from my Battle Gear 3 port.

**An incomplete disc image** is now refused at the start of setup, for example after an interrupted copy.

**On Linux with an NVIDIA card,** the game could suddenly drop to a few pictures a second and stay there until you closed it. It could also happen during setup, which then gave up preparing the opening. The game now notices this within a fraction of a second and goes on at its normal speed. This fix comes from my Battle Gear 3 port.

**Setup on a slow PC** no longer stops preparing the opening while the game is still getting on. If the time is not enough after all, setup finishes, and the last line now says so on Windows too. The game then compiles that part while you play.

Setup builds the game once more after this update, so keep the disc image at hand. Your memory card, keys and settings stay.

## Changes in v1.0.1

[Release files](https://github.com/PipeKnight/tokyo-xtreme-racer-3/releases/tag/v1.0.1)

On Apple Silicon, the new macOS ZIP puts the RecompLauncher profile next to the app. It tells the launcher which app to open for setup and play, so it can find the memory cards in the managed data folder. The DMG remains available for standalone installs. Existing save filenames and locations are unchanged.

## Changes in v1.0.0

[Release files](https://github.com/PipeKnight/tokyo-xtreme-racer-3/releases/tag/v1.0.0) · [release notes](docs/RELEASE-1.0.0.md)

The keyboard is now made for driving. W and S are throttle and brake, A and D or the left and right arrow keys steer, and Q and E change gear. The brake is no longer on the mouse. If you have changed any keys, yours stay; otherwise the new ones replace the old ones at the next start.

For five seconds at the start the game says **F1: menu and quit**.

Controllers that the game does not know by their model now work. Many get their button layout from the community's list. One that is not on the list joins when you press a button on it. If its buttons are in the wrong places, swap them under **F1 → Change keys → Gamepad buttons**.

A controller that comes back after an empty battery or a loose cable belongs to the same player as before. A message says whose controller is gone or back. The last line under Gamepad buttons, Controllers, lets the players swap.

On Linux without a window manager, full screen now fills the screen.

Setup now also lets the graphics driver compile the game's shaders, so the first start no longer waits for them behind a black window. Setup takes a little longer for it.

On a PC without a graphics card that supports Direct3D 12 or Vulkan, Windows offers only a stand-in driver of its own, and the start could crash in it. The game now leaves that driver alone: the processor draws the picture, and a note on the screen names the cause. That is usually too slow to play, so a card with Direct3D 12 or Vulkan (Metal on a Mac) is still needed.

On Linux and macOS, setup no longer fails when preparing the opening takes too long on a slow PC. The game then compiles that part while you play.

Setup builds each version in a folder of its own and removes the ones of older versions when the new one is ready. Updates no longer pile up on the disk, and an update can no longer fail over the files of the version before. If the new build fails, the old files are still there. Your disc and saves are not in these folders.

When the game is too slow, the log now says how busy the processor was and how long the game waited for the graphics card.

Setup runs once more after this update. Your disc and saves stay in place.

## Changes in v0.1.23

[Release files](https://github.com/PipeKnight/tokyo-xtreme-racer-3/releases/tag/v0.1.23)

**Linux:** If RecompLauncher stopped with "Linux tools are missing, outdated or damaged" after a complete setup, this update repairs the installation by itself during its setup, and your memory card stays as it is.

Setup on Linux now also works on systems without `ar` and the other binutils programs, such as SteamOS. When you open the game without RecompLauncher, the disc can also be chosen with KDE's file dialog.

When RecompLauncher starts the game on Windows, no empty console window stays beside it any more. The console can still flash for a moment at the start. The launcher profile now also says that **Play** opens the game directly.

After a save, the copy of the memory card is prepared over several frames instead of all at once. This is meant to shorten the pause that can follow a save.

The Windows, Linux and macOS packages now carry the same icon as the Quiver page.

Setup runs once more after this update. Your disc and saves stay in place.

## Changes in v0.1.22

[Release files](https://github.com/PipeKnight/tokyo-xtreme-racer-3/releases/tag/v0.1.22)

The audio queue can now keep playing through a brief stall even when the game is already below full speed. This reduces short gaps in the sound. Sustained slowdowns can still interrupt playback.

Edge smoothing takes the output pixel footprint into account when reducing the image size.

On Windows, choose **Skip this screen next time** in the portable disc picker. Hold **Shift** when opening the EXE to change settings or select another disc. If the image moves, the picker opens again.

## Changes in v0.1.21

[Release files](https://github.com/PipeKnight/tokyo-xtreme-racer-3/releases/tag/v0.1.21)

Windows now checks the installed build tools before use. If direct launch detects damage, run setup again to restore the affected tools from verified archives. The portable Linux SDK now checks installed files and compiler wrappers. Run `--prepare` once after updating to refresh an older SDK. Your disc and saves stay in place.

## Changes in v0.1.20

[Release files](https://github.com/PipeKnight/tokyo-xtreme-racer-3/releases/tag/v0.1.20)

The runtime now handles common linear transfers and repeated row fills more efficiently. New optional audio diagnostics distinguish inactive voices from voices running at zero register volume. These changes do not guarantee higher frame rates. The standalone Windows disc picker now remembers fullscreen or windowed mode and the race camera, 16:9 request or original 4:3 setting. A standalone play launch with --disc uses these preferences, initially fullscreen with a wide race camera. Explicit display flags override the defaults. Managed and direct launches keep their own settings.

## Changes in v0.1.19

[Release files](https://github.com/PipeKnight/tokyo-xtreme-racer-3/releases/tag/v0.1.19)

At 2× and higher, small indexed HUD sprites that shrink their source textures can keep fine strokes inside each pixel. This does not replace the original fonts. Native-scale GPU readback now shares a submission with preceding draws when possible. The desktop runtime also gains stereo voice diagnostics. Manual resolution changes can reuse shader pipelines at 1× through 4×. Reduced green and purple flashes on clipped road geometry in wide camera mode. Some lighting artefacts may remain.

## Changes in v0.1.18

[Release files](https://github.com/PipeKnight/tokyo-xtreme-racer-3/releases/tag/v0.1.18)

Wide camera rendering now checks both copies of a clipped strip endpoint for invalid colours. Some flashes may remain. After a long display stall the prepared Windows launcher can retry with accelerated SDL presentation on the next launch at 1× through 4×. Manual presentation choices take priority. For smoother gameplay try 4× before 8×. Tested on Windows with SLUS-20831. Other disc revisions remain unverified.

## Changes in v0.1.17

[Release files](https://github.com/PipeKnight/tokyo-xtreme-racer-3/releases/tag/v0.1.17)

Choose 6× Ultra or 8× Extreme for higher internal resolution. The new road and mip filtering options help tune texture detail at a distance. The renderer checks GPU limits, warms up shaders and can return to 1× if a high scale fails. Windows setup also checks and repairs cached launcher files. Filtering now covers the blended road surface. Eligible 6× scenes on Windows use a faster Direct3D 12 path on discrete NVIDIA GPUs.

## Changes in v0.1.16

[Release files](https://github.com/PipeKnight/tokyo-xtreme-racer-3/releases/tag/v0.1.16)

Windows launch reports now show brief drops in refresh rate and how long audio playback needed tempo correction. With optional hitch tracing enabled, the report separates event polling, graphics submission and presentation delays.

## Changes in v0.1.15

[Release files](https://github.com/PipeKnight/tokyo-xtreme-racer-3/releases/tag/v0.1.15)

Windows setup and direct play now restore a missing libwinpthread-1.dll from the local toolchain for runners built with RetroAchievements. The repair retries brief file locks. Diagnostic logs capture graphics stalls and audio interruptions. Keep your existing data folder and saves when updating.

## Changes in v0.1.14

[Release files](https://github.com/PipeKnight/tokyo-xtreme-racer-3/releases/tag/v0.1.14)

At 4x or with Auto Scale, the audio mixer can stretch the existing buffer further during a short stall. It leaves sustained slow playback and full queues alone. Low Spec on Direct3D 12 prefers Immediate when available. Explicit presentation settings still take precedence. The first launch rebuilds the local runner once.

## Changes in v0.1.13

[Release files](https://github.com/PipeKnight/tokyo-xtreme-racer-3/releases/tag/v0.1.13)

Fixed a source of rapid red, green and blue flashes on dark buildings when using the wide camera. Adjacent triangles could give the same corner two very different colours. The renderer now uses the matching neighbour on affected strips. No change to the original 4:3 view is intended. Updating rebuilds the local runner once.

## Changes in v0.1.12

[Release files](https://github.com/PipeKnight/tokyo-xtreme-racer-3/releases/tag/v0.1.12)

For a sharper picture in motion, press **F2** until **Clear motion** appears, or select it under **F1 → Picture look**. This optional mode stops mixing the previous field into the current picture. Fine horizontal lines can shimmer. Choose **Sharp + smooth edges** to restore field blending. The update rebuilds the local runner on first launch.

## Changes in v0.1.11

[Release files](https://github.com/PipeKnight/tokyo-xtreme-racer-3/releases/tag/v0.1.11)

Press **F10** in the game window to sign in to RetroAchievements in Casual mode. **Shift+F10** signs out. Use an in-game memory card to continue. Loading a save state disables achievements until restart. The client is optional and requires a recognized disc and an active set. [Setup and limitations](https://github.com/PipeKnight/tokyo-xtreme-racer-3/blob/v0.1.11/docs/retroachievements.md).

Low Spec and state restores now finish mipmap shader compilation before the first frame to avoid an in-race stall. Startup can take longer.

At a fixed 4× scale, Windows now tries Vulkan first to reduce shader delays. Direct3D 12 remains available as a fallback. The audio buffer waits for 75 ms of sound at startup and after a dropout at this scale. Normal playback keeps its previous target.

## Changes in v0.1.10

[Release files](https://github.com/PipeKnight/tokyo-xtreme-racer-3/releases/tag/v0.1.10)

Open **F1 → Change keys → Gamepad buttons** to swap any two face buttons, shoulder buttons or stick clicks. The layout is saved across restarts. The quick menu keeps its original controls so you can always undo a swap. Classic and Racing Triggers both support the new layout. Analog pressure now rounds to the nearest byte.

Windows setup now recovers from interrupted extraction of the runtime sources.

## Perspective texture filtering

Use Auto for dynamic scaling or Low Spec for reduced GPU load. For a fixed scale, choose 1× through 4×, **6× Ultra** (--render-scale 6) or **8× Extreme** (--render-scale 8). The last two are session-only in the F1 menu. They reserve 576 MiB and 1024 MiB respectively for scale-dependent buffers, in addition to normal graphics memory. If the device rejects that reservation, the game starts at 1× or keeps the previous scale during play. A successful allocation does not guarantee full speed. Try 4× if the game clock slows down.

Starting at 6× or 8× prepares both high-scale shader sets and a return to 1× when the device supports them. Set `PS2_PREWARM_ULTRA=0` to prepare only the selected scale for a shorter startup. Set `PS2_PREWARM_ULTRA=1` to prepare both high scales when starting at a fixed 1×–4×. Live switches can still pause during graphics memory transfers.

On Windows with a discrete NVIDIA GPU, Direct3D 12 can use a specialized 6× shader with `--road-filter 2` or `--road-filter 4`. It skips texture and blend setup for triangle samples outside the shape. Only plain batches with 32-bit color and 16-bit depth qualify. Strip, split and mip-table draws keep their usual shaders. Set `PS2_GS_COLOR32=0` before launch to compare the generic path on the same device.

To check the change, use the highway replay below, output at 1680×720 and match the final picture hashes by field number around 12500–12514. Verify both tap counts and check the log for `6x 32-bit color / 16-bit depth specialization` only in the enabled run. At 1×, 4× and on Vulkan the message should be absent for the active scale. Disable extra scale prewarming when checking this log at lower scales. Measure frame times in a separate run without picture readback.

If the graphics driver rejects a built-in shader during validation, the game skips further attempts at that scale until you restart. A failed memory allocation can be retried in the same session.

In builds made from this checkout, try `--road-filter 2` or `--road-filter 4` to sample distant road textures along their projected major axis. Use `--road-filter off` to restore original sampling. These options work independently of internal resolution. They can affect other perspective textures and increase GPU load. The default is off.

The highway base texture uses destination alpha. Ignoring every blended draw left the asphalt unchanged even when filtering was selected. This build includes depth-writing 4-bit indexed surfaces with the matching blend equation. Screen copies, sprites and ordinary translucent overlays remain excluded. For less shimmer at low internal scales, try four taps before increasing the render scale.

For a regression check, use a local NTSC SLUS-20831 highway replay in chase view with the yellow chevron sign to the right of the car. Keep the wide camera, inputs, field numbers and guest mip settings identical. The test clip starts from field 12446 with throttle from 12452. Capture raw PPMs for fields 12502 through 12508. Use an unfiltered 6× reference, a 1× run from the previous shader and a 1× run with the new one, both at the same tap count. Run `python tests/road_layer.py REFERENCE BEFORE AFTER` for two and four taps. The test compares moving road detail against the centered reference and checks the sign, map, car and bright gauge labels. The boxes are specific to this clip. No game state is included.

Use `--mip-filter guest` for the game's own mip settings, `base` for level zero or `blend` to interpolate existing levels. The last option has no effect on a surface with only a base texture.

## Changes in v0.1.9

[Release files](https://github.com/PipeKnight/tokyo-xtreme-racer-3/releases/tag/v0.1.9)

Choose **Low Spec (1x, fewer workers)** or **Low Spec (1x, single core)** under Internal resolution. On Windows and Linux you can also use `--render-scale low-spec` or `--render-scale low-spec-single`. Both limit background work and default to a 640 x 480 window unless you choose another size or fullscreen. Game effects and timing stay enabled. Compare with Native 1x on the same course. The single-core option combines drawing and game logic on one thread. Use it only if it improves frame times on your computer.

## Changes in v0.1.8

[Release files](https://github.com/PipeKnight/tokyo-xtreme-racer-3/releases/tag/v0.1.8)

Download the Windows portable EXE or Easy Setup ZIP, Linux x64 AppImage or tarball, or the new macOS 15+ Apple Silicon DMG. Each package prepares the game from your own PS2 ISO.

Linux packages target x86-64. SteamOS gameplay is unverified. On macOS, install the Xcode command line tools and Homebrew under /opt/homebrew, then run `brew install bash coreutils gnu-sed cmake ninja sdl2 pkgconf python`. The app uses ad hoc signing without Apple notarization. CI checks the mounted app and launcher. A full race and save reload on a Mac still need testing. An earlier Linux candidate prepared a retail disc and ran 600 headless frames under Ubuntu in WSL.

## Changes in v0.1.7

Fix a VU1 compiler error in the previous release. Ordinary vector multiplies could emit two results with the same variable name, forcing the runtime to interpret the program. The exact SIMD path now runs only for instructions that request it. Install this build and let setup finish before playing.

## Changes in v0.1.6

The quick menu preserves buffered audio. The keyboard guide now shows the correct PS2 button labels. SDL presentation now overlaps drawing and downloads at high render scales. At 3x and 4x, eligible interlaced frames transfer half as many bytes while preserving every output row.

## Changes in v0.1.5

RecompLauncher Easy Setup now checks the disc boot ID and the root file `BUILD.TOC`. The game still verifies its own archives and program before building. No whole-disc hash is required. The shared `PBPX_955.06` language selector requires the matching game files.

If Easy Setup rejects a different pressing, try the portable EXE directly. It still checks the disc structure independently of the launcher ID list. Please report the boot ID and region, without uploading game files.

Known boot IDs for Easy Setup include `SLUS-20831`, `SLPM-65308`, `SLPM-74204`, `SLAJ-25018`, `PBPX-95506`. Regional IDs are candidates for recognition. They do not certify gameplay on every release. See the [RecompLauncher input guide](https://github.com/elripalda/RecompLauncher/blob/main/docs/DEVELOPERS.md#ids-for-each-console) and [PCSX2 game index](https://github.com/PCSX2/pcsx2/blob/master/bin/resources/GameIndex.yaml).

## Changes in v0.1.4

On Windows, fullscreen now requests physical pixels from SDL on scaled displays. An explicit SDL DPI setting still takes precedence. Render scale and monitor resolution remain independent.

Windows setup retries a failed tar extraction of portable tools with .NET. A native build failure now saves the first detected error and up to 100 recent lines in logs/last-build-error.txt under your data folder. Remove personal paths before sharing it.

The window title now shows the guest refresh target. Windows launcher reports group measured refresh rates by internal render size. A refresh can repeat an animation frame.

## Checking FPS and internal resolution

In windowed mode, compare fixed 1x and 2x on the same stretch of road.
The title shows the measured guest refresh rate and its 50 or 60 Hz target.
A refresh can repeat a picture. Use the rendered dimensions to check internal
resolution separately from the window size.

After a Windows session, look for a `[report]` line in the launcher output.
For example, `refresh-2x=1024x896/59.9of60Hz/n=12` means a median of 59.9
refreshes per second across 12 samples at that render size. Sampling skips
startup, the F1 menu and scale transitions. For long logs only the beginning
and end are read. Missing samples do not imply a zero frame rate.

## Wide race camera

Choose **Picture format → Wide race camera (fit window)** in RecompLauncher or run the EXE with `--wide-camera --fullscreen`. For a window try `--wide-camera --window-size 1680x720`. Run setup again before using `--direct`.

This option expands the horizontal field of view to fit the window up to 32:9. The original vertical framing is preserved. The HUD stays near the center. Render scale and frame timing are independent. The default 4:3 mode and the old `--widescreen` request are still available.

I compared a race camera at 21:9 with the same scene at 4:3 on Windows. Menus, replays, other cameras and other disc editions may differ. Objects near the edges can appear late if the game culls them. Use 4:3 to restore the original framing.

The [PCSX2 widescreen patch collection](https://github.com/PCSX2/pcsx2_patches) provided useful background on the original camera parameters. This implementation checks the paired camera data at runtime and computes the width from the current window.

## Window presentation

If the first few frames stall on Windows, try **Window presentation → SDL compatibility** in RecompLauncher or launch with `--presentation sdl`. The GPU still renders the game. SDL handles the final window copy, which can add overhead. Compare the same section at 1× first. Choose **Standard** or `--presentation standard` to return to direct presentation.

Use `--vsync auto` for the default, `--vsync on` to request synchronization or `--vsync off` to request immediate output. The display driver may override the request. This setting preserves the original game speed.

## Unreleased changes

The runner now writes a snapshot of the memory card in the background after 50 quiet frames. Normal exit waits for pending saves. Existing card files and backups keep their format. Set `PS2_CARD_TIMING=1` to log validation, backup and replacement times.

If moving signs or cars leave double edges, press **F2** until **Clear motion** appears, or choose it under **F1 → Picture look**. This optional sharp filter uses only the current field on interlaced pictures. It can make thin horizontal details shimmer. Switch back to **Sharp + smooth edges** to blend fields again. The choice is saved as `look = clear_motion` in the active keys file. Internal scale and window size stay the same.

Open **F1 → Reset picture filters** and confirm the reset to restore the default picture look and text filter. The picture look changes immediately. The text filter takes effect on restart. Launch overrides, resolution, fullscreen mode and controller bindings stay in place.

If loud sounds crackle, try **F1 → Mix headroom**. Start with 3 dB and raise it to 6, 9 or 12 dB if needed. Higher values make the whole mix quieter so peaks have more room before clipping. The change takes effect on resume and is saved as `mix_headroom_db` in `keys.ini`. Choose 0 dB for original volume. This setting cannot restore distortion in the original recording or prevent stalls.

The audio player can slow down sooner when a frame blocks sound production. It shortens the search for matching audio samples when the buffer is nearly empty and reduces the extra latency after a stall. This helps with brief interruptions. A long graphics or disk stall can still cause silence.

## Disc variants

PBPX_955.06 selects ENG.PSX with BUILD.ENG or RUS.PSX with BUILD.DAT. The selector reports PAL. The supplied language programs refer to SLUS-20831 saves. Their bytes differ from the standalone SLUS_208.31. Use `-DiscLanguage Russian` for both Prepare and Play to select the alternate program. English is the default. During Prepare the inspector stages only the requested game executable in the local build folder. Each program gets a separate cache. Use separate player directories when testing incompatible saves.

## Portable Windows build

The primary download is TXR3Recomp-Windows-x64.exe. The Easy Setup ZIP contains that same executable and recomplauncher.json. Both need an extracted PS2 DVD ISO and network access to download build tools on first use. Neither contains a game, compiled game code or a memory card.

To build from source, run these commands from the repository root in PowerShell on Windows x64. The packaging script verifies the upstream archive against the project's pinned digest.

~~~powershell
$rev = '157e1781de61c1b338986a8f6350024838c048f1'
$archive = Join-Path (New-Item -ItemType Directory -Force -Path .\local).FullName "ps2-native-recomp-$rev.zip"
Invoke-WebRequest -Uri "https://codeload.github.com/exoteric33/ps2-native-recomp/zip/$rev" -OutFile $archive
.\scripts\New-WindowsRelease.ps1 -BackendArchive $archive
python -B .\scripts\Check-Package.py .\build\windows-release-x64
~~~

Python on PATH is only needed for the package check. To try the packaged launcher, start the EXE and select the ISO, or supply the paths explicitly.

~~~powershell
$exe = '.\build\windows-release-x64\TXR3Recomp-Windows-x64.exe'
$disc = 'C:\Games\TXR3Recomp.iso'
$data = 'C:\Games\TXR3RecompData'
& $exe --inspect-disc --disc $disc --data-dir $data
& $exe --prepare --disc $disc --data-dir $data
& $exe --direct --disc $disc --data-dir $data --controller-layout racing-triggers
~~~

Use the same writable data folder on each launch. Keep the ISO available. Direct play uses the prepared tools and runner without opening PowerShell. Repeat preparation after changing programs or replacing a broken cache. If Windows has disabled short file names and the installation path contains square brackets, pass the same short, bracket-free --setup-dir on every command. This keeps the compiler files separate from the player folder.

On a supported bilingual disc, append --disc-language russian to all three commands to select the alternate program.

The first installation in a directory with spaces and brackets exposed two failures in tool probing and CMake discovery. After both fixes, setup reused the downloaded tools, built the runner, warmed 1,500 frames and launched directly for 200 frames. Removing one VU cache file triggered a rebuild. A separate fix for Windows PowerShell path expansion let a subsequent ordinary launch recover a missing file and run for 200 frames. The test used the standalone SLUS-20831 disc and an isolated player folder.

### Reproduce the installation check

Use an unused local folder. This test provisions tools, builds the game and writes a private test cache. Reserve several GB. The ZIP is unpacked in a path containing both spaces and brackets. The test exercises the profile arguments, verifies 200 frames of direct play, removes one test library from the cache, runs setup again and checks 200 frames through the standalone EXE. It preserves the logs under the test folder. Treat the folder as private.

~~~powershell
python -B .\scripts\Check-Installation.py .\build\windows-release-x64 $disc .\local\fresh-check
~~~

For a faster follow-up, point --setup-dir at a separate test installation with the same backend. Record that reuse when reporting results.

## First run from source

Use 64-bit PowerShell on Windows. Supply an extracted DVD ISO and keep it available for subsequent launches. If you have a compatible portable toolchain, add `-ToolsDirectory 'C:\path\to\portable'` to each command. Otherwise setup provisions tools locally.

~~~powershell
$disc = 'C:\Games\TXR3.iso'
.\scripts\Run-Windows.ps1 -Disc $disc -Mode Inspect
.\scripts\Run-Windows.ps1 -Disc $disc -Mode Prepare
.\scripts\Run-Windows.ps1 -Disc $disc -Mode Play -Direct
~~~

The inspector reads SYSTEM.CNF, the boot executable, BUILD.TOC, BUILD.DAT and MOV/MV1/SB01OP.PSS. It checks the MIPS ELF and compares the selected program bytes when reusing local runners. The checksum in the setup script authenticates the backend download only. An alternate layout with a different opening movie path needs separate review.

## Options and limitations

- For windowed or full-screen play, use `-VSync Auto` (default), `-VSync On` (FIFO) or `-VSync Off` (immediate if supported). Check `[gpu] presenting with` in the runner log for the actual mode. The game keeps its original PAL or NTSC speed limit in all three modes. Headless checks do not exercise VSync.
- Use `-ControllerLayout classic`, `racing-triggers` or `wheel`. The trigger layout maps RT and LT to pressure on Cross and Square. Face buttons remain available. For the original R2 or L2 action, hold Back (View) and press RB or LB within 300 ms. Release both to return to the normal bumper controls. Tap Back alone for Select. Physical adaptive resistance is pending.
- F6 calibrates the wheel and pedals. Leave physical output disabled. For simulated PS2 USB feedback, set `$env:PS2_WHEEL_FFB = 'trace'` before launching with the wheel layout. This records requests without driving the motor.
- `-WindowSize 3440x1440`, `-Fullscreen`, `-Widescreen` and `-RenderScale 1` through `4` are separate controls. Widescreen requests 16:9. Wider windows retain the picture aspect. Expanded horizontal FOV is pending.
- The player directory defaults to `local/player`. Use a separate `-DataDirectory` for tests. The opening warm-up uses temporary state. Only the SLUS-20831 1.00 opening currently has a test route. Other revisions use live compilation.
- To test a longer cache warm-up from source, set `$env:PS2_TXR3_WARM_DRIVE = '1'` before `.\scripts\Run-Windows.ps1 -Disc $disc -Mode Prepare` and run `Remove-Item Env:PS2_TXR3_WARM_DRIVE` afterwards. This extends preparation from 1,500 to 13,100 frames on direct SLUS-20831 1.00 and discards the temporary card. Alternate boot programs keep the short route. A completed extended cache also satisfies standard preparation. This can reduce live VU compilation but adds setup time and has no demonstrated frame rate benefit.
- If the NVIDIA Direct3D 12 driver faults during preparation, setup tries Vulkan in a fresh directory. A successful Vulkan recovery records a local preference. An explicit `PS2_GPU_BACKEND` on a play command takes priority. A graphics fault while playing is not automatically retried.

## Checks

~~~powershell
python -B -m unittest discover -s scripts
$tools = 'C:\path\to\portable'
$native = 'C:\path\to\backend\build\native-txr3-slus-20831-0001'
.\scripts\Test-Controls.ps1 -NativeDirectory $native -ToolsDirectory $tools
~~~

The control checks use SDL virtual devices, guest pad responses and a mock motor. The test pauses the guest, verifies that input is suppressed and closes the menu before measuring pressure. The default quick menu selects Resume with A, so the test uses X to verify suppression and B to exit.

## Virtual wheel driving check

After Prepare, run one Windows test at a time with the same disc, setup and tools directories.

~~~powershell
.\scripts\Test-Route.ps1 -Disc $disc -VirtualWheel
~~~

This test opens an SDL window and uses a separate card and calibration under `local/qa`. Leave physical controllers and the keyboard idle. It uses the virtual controller identity from the pinned Windows SDL2 build. A change to that identity requires checking the test calibration. The menu inputs come from the normal scripted route. On the road, the wheel profile maps two independent stick axes to pedals and a third to steering. The script checks half and full throttle, left and right lock, return to center, braking, unplug with the brake held, brake input after reconnect and final release. Inspect the four frames for acceleration and stopping. A log alone cannot prove that the car moved.

The test forces USB trace mode and leaves physical output off. Startup calibration requests are counted separately from later commands. A startup sweep alone does not establish steering feedback. The test runs without a frame limit on presentation speed and is unsuitable for measuring sound or frame pacing.

In a separate test build, the game polled the virtual Driving Force over USB. Simulated Start and Cross on that endpoint did not complete the menu route. With pad input through the menus and only USB input on the road, the transmission stayed in neutral. The trace contained nine blocked initialization commands and no subsequent force commands. Use the pad-based wheel path for driving. Physical force feedback remains unverified.

### Output resolution check

After updating the launcher, run Prepare again to rebuild any runner that ignored `--window-size`. The update leaves memory cards in place. The accepted window range is 320–7680 pixels wide and 240–4320 pixels high. Without an explicit size, the default is 960×720 or 1280×720 with `--widescreen`. Desktop fullscreen uses the current display mode. Internal render scale is independent.

For example, run the following check from the repository root with the prepared EXE, ISO and setup directory. Add `--tools-dir` if Prepare used an external toolchain.

~~~powershell
python -B .\scripts\Check-Display.py $exe $disc $setup --fullscreen
~~~

This launches short, visible tests with saves disabled. The script compares the requested dimensions with the SDL client area and the actual WebGPU surface and viewport. On a 3440×1440 surface, the expected centered image is 1920×1440 at 4:3 and 2560×1440 at 16:9. The rest of the window contains side bars. This check covers presentation geometry. Check game cameras, HUD, mirrors and road visibility separately during play.

## Checking the render size

After rebuilding the Windows runner from this source, check the window title during gameplay. The GPU path shows the active multiplier and the size of the image it generates before fitting it to the window. For example, `2x 1024x896` means the game supplied a 512 by 448 picture. The title samples the renderer about once a second. A brief transition can occur between samples.

The window dimensions, the picture aspect ratio and the internal render scale are independent. Changing the output size alone cannot widen the camera view. When reporting a display issue, include the title reading, the scene and whether you used Auto. Remove personal paths before sharing logs.

## Automatic render scale

Select **Auto (2x to 1x)** under render scale or pass `--render-scale auto` after preparing the updated runner. The GPU renderer starts at 2x and compiles the 1x shaders before gameplay. Startup takes longer. The output window and aspect ratio stay unchanged.

If the median refresh interval exceeds the original timing budget by more than 3% for two consecutive one-second windows, the renderer requests 1x for the rest of the session. A pause or interval above 100 ms resets the measurement. The test covers menus as well as racing. It measures timing, so CPU or storage delays can influence the decision. A lower scale cannot fix those delays.

Auto never writes the fallback into `keys.ini`. Choosing a resolution in F1 returns to manual control when you close the menu. Only the final choice takes effect. The first use of a new manual scale may still take time to compile shaders. Restart with Auto to try 2x again. For a fixed scale use `--render-scale 1` or `--render-scale 2`. This option does not change the default. The game may draw some HUD elements at a different internal resolution after the switch.

## Frame pacing and sound

Run the following command after preparing the disc. Use the same setup and tool directories as Prepare. Keep the game window active and close other games.

~~~powershell
.\scripts\Test-Route.ps1 -Disc $disc -MeasurePacing -WithSetup -RecordGameAudio -RenderScale 1 -VSync Off -WindowSize 1280x720
~~~

This plays the scripted route at the original speed limit in a new local QA profile. Omit `-WithSetup` for an empty translation cache. The test writes per-frame timings and a standard error log, including the actual GPU and the audio summary. With a GPU submission worker (normally at 3x and 4x), use the frame log to find stalls. The script keeps the worker active and logs individual SDL operations taking at least 250 ms. Without a worker it records detailed stalls above 100 ms. `-RecordGameAudio` optionally writes the game's own stereo output, including silence, to a local WAV file. No microphone or system audio is recorded. Keep the recording private. A missing audio summary fails this check. Inspect reported stalls and listen for interruptions.

Timing runs skip screenshots, visual checks and the second boot. Repeat the normal capture route separately for those checks. The uncapped virtual wheel test cannot measure normal frame pacing.

## Repeatable capture

After Prepare, run `.\scripts\Test-Route.ps1 -Disc $disc` with the same setup and tool directories. The script starts at frame zero in a fresh profile and counts blocking EE compilations during play. It checks for a clean stop and capture files. By default the profile starts cold. Add `-WithSetup` to run setup in another fresh profile first. Check the setup log for warm-up coverage on your disc revision. Inspect the frames manually. The script sends guest buttons directly. A successful capture says nothing about physical pedals or force feedback.

## Development checks on 15 December 2026

Windows x64, NVIDIA RTX 4070, headless Vulkan, 1×. These checks cover the supplied disc variants only. Separate cold builds shared development tools and backend source on this PC. The disc inspector selected only the intended game across five local images.

- The standalone disc reached Quest, purchased an Isuzu Piazza XS Turbo and entered the inner C1 from Kandabashi. Throttle and braking moved the car and brought it to rest. A separate traffic run reached Shibakoen. A close vehicle obscured the chase view during one stop.
- After returning to the garage, System → Save Game Data reported success on a new test card. A fresh process with a copy of that card and no snapshot selected Continue and restored the Isuzu, day 2 and 20,200 CP. This drive recorded zero battles.
- The multilingual disc built a separate English runner and reached Quest and the manufacturer selection screen. A separate 14,320-frame run with the Russian program on a new profile reached the localized course selection, Takebashi JCT at 58 mph, and a complete stop.
- The first standalone Direct3D 12 run hit an NVIDIA driver fault at frame 641. The Vulkan retry completed 1,500 frames. A separate cold profile completed on Direct3D 12. Repeating setup reused the cache.
- Run `./scripts/Test-Route.ps1 -Disc $disc -Battle` on the standalone English disc to repeat the C1 test. It starts a new profile, formats only its disposable card and uses a copy for a fresh process. Add `-WithSetup` to include warm-up. Check the images manually. The script checks card I/O, capture presence and an unchanged copy.
- In the first battle, flashing R2 challenged Rolling Guy No. 4. The loss earned 120 CP at frame 18300. Day 1 recorded one loss and one mile at 22195. Save succeeded at 27500. Continue restored the Isuzu on day 2 with 20,320 CP and the name Unlimited Beginner at 4510. Holding R2 in the garage after leaving the submenu showed one loss, zero wins and zero draws at 5930.
- A separate virtual SDL controller run triggered the challenge with Back + RB, accelerated on RT and stopped on LT. The fixed guest event script bypasses SDL. Keep these tests separate.
- Replayed the same C1 start with virtual RT values of 0, 8192, 16384 and 32767 from frame 12500 for 1000 frames. The guest received 0, 63, 127 and 255 on Cross. At frame 13490 the first two runs showed 0 mph, half travel showed 70 mph and full travel 71 mph. Full LT from frame 13550 sent 255 on Square and stopped the car by frame 13999. Check the narrow response range on a physical pad before deciding whether to offer a curve.
- The full cold route on Vulkan at 1× completed 28,400 frames plus 6,200 in the new process. The only blocking EE translation occurred at frame zero (2.0 seconds). The copied card stayed byte-identical after loading.
- Close traffic on C1 exposed a chase camera blackout. The rival's cutout pass projected vertices beyond its 16-bit depth range. Up to v1.0.3 a workaround rejected those triangles in this pass while preserving the strip. It is off since v1.0.4, because the kick-delay patch removed the cause. To compare, set `PS2_TXR3_CAMERA_GUARD=1` for one run.
- Run `python scripts/Check-Camera.py "<profile>/frames"` on the standalone English battle captures. Without the fix, frames 15395, 15400 and 15410 failed. Replaying the same approach on Vulkan passed all 12 samples at 1× and 2×. An additional 80 consecutive frames at 1× passed. Check the rival, signs and road visually as well. A passing dark-pixel test alone cannot establish that the scene is correct.
- Check traffic on more routes, wins, unlocks and all three cities before release.

Setup and unattended captures now start up to two VU compiler jobs at normal priority. Raising the priority of a compiler wrapper after launch can leave its child processes at low priority. Interactive play keeps the backend defaults.

### Presentation smoke test

A Vulkan launch requesting a 1280×720 window on the RTX 4070 reached the 200-frame limit with VSync On at 1× (FIFO) and Off at 2× (Immediate). The runner log confirmed the requested presentation mode. This short run does not measure race performance or audio sync.

### Shared setup and short captures

When another setup owns the same build directory, the Windows setup script waits up to five minutes for the exclusive file handle. It reports progress every 20 seconds. Let the other setup finish before retrying. Keep the lock file in place. The file may exist when no process owns it. Other file errors still stop setup immediately.

`Test-Route.ps1` waits for queued VU jobs before the runner exits. Short captures previously interrupted the last compiler or linker processes, which could leave a code 1 message after the frame limit. The PowerShell runner enables this wait for headless frame captures and the existing setup warm-up. Exclude shutdown time from frame-time measurements.

### Local package check

Setup began with an empty folder and downloaded its own tools. The packaged profile passed preparation, 200 frames of direct play, repair after a missing VU library and 200 frames of normal portable play without rewriting the completed cache marker. The check used Vulkan on Windows x64. No player memory card was created.

### C1 battle at normal speed

On Windows 11 build 26320 with a Core i7-12700 and Intel UHD 770 (101.7092), the standalone SLUS-20831 ran for 28,400 frames from a new test card with previously prepared EE and VU caches. Vulkan used Immediate presentation, a 1280×720 request and 1× rendering. This older runner ignored the requested dimensions and used its 960×720 default. This test used scripted guest buttons with no frame capture. Across frames 12,500–19,500 the average was 57.30 FPS, the 1% low was 43.59 FPS and the longest frame was 24.47 ms. There were no logged audio underruns, blocking EE compilations or interpreted VU calls in that interval. Music, engine and tire sounds were audible in sampled clips. A new process read the copied card without a page write. The garage showed day 2, 20,320 CP and one loss.

Two earlier stalls remain open. The audio queue emptied at frame 29 and at frame 11,216 during loading. The stalls lasted 981 and 201 ms. A second boot with WebGPU timing diagnostics reproduced both at 425 and 242 ms. The first interval showed a delay finishing graphics commands, the second a delay acquiring the presentation surface. Both boots used the same prepared code caches. This result is specific to one machine and driver.

### Windows v0.1.0 verification

The [GitHub Actions build](https://github.com/PipeKnight/tokyo-xtreme-racer-3/actions/runs/49550069675) produced the portable EXE and Easy Setup ZIP. Both files passed provenance verification against the source commit. The published file digests matched the build. The ZIP contains the identical executable and its launcher profile.

On Windows 11 x64, a fresh player directory with spaces and brackets reused a dedicated test toolchain. The ZIP prepared the game and started a 200-frame test. After removal of one generated VU library, setup repaired the cache. The portable EXE then started without repeating the warm-up. A separate upgrade test restored day 2, one loss and 20,320 CP on C1 from a copy of an earlier test card. The original and copy retained the same checksum.

The released executable used Vulkan in a test profile with the recovery preference present, Direct3D 12 with an explicit override and Vulkan again after the override was removed. The 3× and 4× checks covered 500 opening frames each. For racing, start at 1×. Ultrawide windows preserve the requested aspect ratio with side bars.

### Changes in v0.1.3

Auto Scale starts at 2x and can switch to 1x during play. The renderer prepares the 1x shaders at startup to reduce pauses. The F1 menu applies the final resolution choice when you finish adjusting it.

### Changes in v0.1.1

Source builds also honor `PS2_GPU_BACKEND` and the saved Vulkan preference during cache repair. An explicit choice takes priority for that run. If repair fails after a library goes missing, setup leaves the cache incomplete and retries on the next preparation. The original release files have not changed.

### Release v0.1.23

Published on 27 December 2026 from `8bc691a`, built in [run 52002304960](https://github.com/PipeKnight/tokyo-xtreme-racer-3/actions/runs/52002304960).

- [x] v0.1.23 on Linux in an empty folder, with only the programs that SteamOS has: the setup and two starts with `--direct`. The repair of an installation that refuses to start was tested with Tokyo Xtreme Racer Zero, which uses the same setup script.
- [x] Pictures of the opening from the same installation, looked at.
- [x] The update of the patched sources from the last five releases in Windows PowerShell, on GitHub, without a disc and without building the game.
- [x] The finished EXE under Wine: its files, its disc check with the right disc and a wrong one, and no console window beside a stand-in for the game.
- [ ] The whole setup and the game on a real Windows PC, a Steam Deck and a Mac.
- [ ] Whether the pauses after a save are shorter in this game.

### Release v1.0.2

Published on 29 December 2026 from `8541bde`. The commits after it are not part of this version.

Checked with the finished files and the American disc `SLUS-20831`, on Linux with an NVIDIA card:

- [x] Checksums, and the contents of all packages against the commit.
- [x] The update from v1.0.1: memory card and keys stayed as they were, and a quick save from v1.0.1 still loads.
- [x] The whole setup, a start, the preparation of the graphics card and all 34 choices of the launcher settings.
- [x] One battle against a rival up to the result: 380 of 380 pictures and the sound are the same as in v1.0.1. The program lost the battle.
- [x] The save in the game: 188 of 188 pictures and the sound are the same as in v1.0.1. A restart with it: 124 of 124 pictures and the sound are the same as in v0.1.23.
- [x] The finished EXE under Wine: its files, its disc check with the right disc and a wrong one, and the begin of the setup. A stand-in took the place of the game.
- [x] The start with an input as broken as on the affected PCs, on Windows on GitHub. A small program stood in for the game.
- [x] Why the sound of a drive was not always the same: in 2 of 5 drives, one voice started one picture (17 ms) later than usual, and v1.0.1 did this too. It was my test, not the game. The test pressed the buttons in real time, so a press could reach the game one picture later. With each press set at an exact picture, four drives of v1.0.2 gave the same sound, byte for byte.
- [ ] The whole setup and the game on a real Windows PC, a Steam Deck and a Mac.
- [ ] The Japanese and other discs that setup recognizes.
- [ ] AMD and Intel graphics cards, real controllers and wheels.

### Release v1.0.3

Published on 31 December 2026 from `ffd9f29`, built in [run 52646149267](https://github.com/PipeKnight/tokyo-xtreme-racer-3/actions/runs/52646149267). The commits after it are not part of this version.

Checked with the finished files and the American disc `SLUS-20831`, on Linux with an NVIDIA card:

- [x] Checksums, and the contents of all packages against the commit.
- [x] The update from v1.0.2: it builds the game anew. Memory card and keys stayed as they were, a quick save from v1.0.2 still loads, and 5 of 5 pictures are the same as in v1.0.2.
- [x] The sound of a scripted run of 56 seconds: byte for byte the same as in v1.0.2.
- [x] The preparation of the graphics card in the setup, with an empty cache and again with a full one.
- [x] A second start while the game runs: it is refused, the first game goes on and its memory card stays as it was.
- [x] The finished EXE under Wine: its version, its disc check with the right disc and a wrong one, and the begin of the setup. A stand-in took the place of the game.
- [x] The finished EXE, marked as a file from a browser, on Windows on GitHub with a made-up disc: the setup installs its tools. It ended before the compiler, because the site of one tool (BusyBox) did not answer GitHub's machine.
- [ ] A battle and the choices of the launcher settings. They were checked in v1.0.2, and one line of the renderer's picture cache is the only change to the game since.
- [ ] The shorter start with Direct3D 12 and the older FXC shader compiler. It needs Windows.
- [ ] The whole setup and the game on a real Windows PC, a Steam Deck and a Mac.
- [ ] AMD and Intel graphics cards, real controllers and wheels.

### Release v1.0.4

Published on 31 December 2026 from `535040c`, built in [run 52942546820](https://github.com/PipeKnight/tokyo-xtreme-racer-3/actions/runs/52942546820). The commits after it are not part of this version.

Checked with the finished files and the American disc `SLUS-20831`, on Linux with an NVIDIA card:

- [x] Checksums, and the contents of all packages against the commit.
- [x] The update from v1.0.3: it builds the game anew. Memory card and keys stayed as they were, a quick save from v1.0.3 still loads, and 5 of 5 pictures are the same as in v1.0.3.
- [x] A battle in Tokyo from a new game to the save after it, in seven pieces, against v1.0.3: the sound and the written memory card are the same. The pictures differ where this version corrects them: distant lamps, distant walls and road markings, and some building fronts. In one picture v1.0.3 covers more than half of the view with a black shape when the rival comes close, and v1.0.4 does not. The program lost the battle.
- [x] A restart with this card: 124 of 124 pictures and the sound are the same as in v1.0.3, and the card stayed as it was.
- [x] The distant lamps in Tokyo, Nagoya and Osaka, before and after, on a test build with this correction.
- [x] The sound of a scripted run of 56 seconds: byte for byte the same as in v1.0.3.
- [x] The preparation of the graphics card in the setup, with an empty cache and again with a full one, and a start with each of the 34 choices of the launcher settings.
- [x] A second start while the game runs: it is refused, the first game goes on and its memory card stays as it was.
- [x] The finished EXE under Wine: its version, its disc check with the right disc and a wrong one, and the begin of the setup. A stand-in took the place of the game.
- [x] The finished EXE, marked as a file from a browser, on Windows on GitHub with a made-up disc, with `--prepare` and by double-click: the setup installs its tools. It ended before the compiler, because the site of one tool (BusyBox) does not serve GitHub's machine.
- [x] The files on the public page: all are the checked ones. The AppImage from there did the whole setup into an empty folder and started twice.
- [ ] Battles in Nagoya and Osaka.
- [ ] The whole setup and the game on a real Windows PC, a Steam Deck and a Mac.
- [ ] AMD and Intel graphics cards, real controllers and wheels.

### Release v1.0.5

Published on 1 January 2027 from `a6ea6b3`, built in [run 53144937309](https://github.com/PipeKnight/tokyo-xtreme-racer-3/actions/runs/53144937309). The commits after it are not part of this version.

Checked with the finished files and the American disc `SLUS-20831`, on Linux with an NVIDIA card (RTX 4000 SFF Ada):

- [x] Checksums, and the contents of the Linux and macOS packages and of the EXE against the commit.
- [x] Setup from an empty folder: 264 vector programs, no place left out. The update from the public v1.0.4: memory card and keys stayed as they were, and two starts after it.
- [x] The recorded race and a restart with the saved card: all 692 compared pictures and the whole sound are identical to v1.0.4.
- [x] Pictures of the real window at 4x and 6x, on the result page of a battle, without and with the new picture: the double edges of letters and lines are gone.
- [x] The sound of another scripted drive, twice with each version on the graphics card: all four are the same byte for byte.
- [x] The same race with only the new search for graphics programs: nothing was left to compile on the way.
- [x] Auto, in TOCA Race Driver 3 with the same change: from a cold start it stayed at 2x until the compiling was over, where the old version went down to 1x at once.
- [x] All 34 choices of the launcher settings on the graphics card, a quick save from v1.0.4, the preparation of the graphics card, and a second start while the game runs: it is refused, and the first game goes on.
- [x] F1 with real keys, the controller and wheel tests, and closing the game while it compiles: gone after 0.6 seconds on the graphics card, all compilers ended.
- [x] The finished EXE under Wine: its version, its disc check with the right disc and a wrong one, and the begin of the setup. A stand-in took the place of the game.
- [ ] The Japanese discs `SLPM-65308` and `SLPM-74204` with the new setup step and the new picture.
- [ ] The speed of the clearer picture on a weak graphics card.
- [ ] Why the sound of that drive once differed between the two versions with processor drawing on a very busy computer.
- [ ] The whole setup and the game on a real Windows PC, a Steam Deck and a Mac.
- [ ] AMD and Intel graphics cards, real controllers and wheels.

### Launcher Features in RecompLauncher

RecompLauncher counts four features since December 2026. Results out of six in older notes use the previous scale.

On 26 December 2026 the Developer Hub showed 3 of 4 for this game with Easy Setup, Game Settings and Cloud Saves. Straight to Game was missing because the profile did not say what Play opens.

- [x] Start the released v0.1.22 packages with the launcher's own arguments and list every window. The Linux AppImage and the Windows EXE under Wine open the game without the disc picker. A small test window stood in for the compiled game. As a control, a normal start of the EXE showed the picker.
- [x] Add `"opens": "game"` to `start` in `recomplauncher.json` and cover it with a unit test.
- [x] Close the empty console window that stayed beside the game when RecompLauncher started the Windows EXE. It can still flash at the start. Messages and the exit code reach the launcher as before.
- [ ] Repeat the start in RecompLauncher on Windows and with the macOS package.
- [ ] Confirm 4 of 4 on the Hub card. RecompLauncher reads the profile inside the release; v0.1.23 is the first with the entry.

### Checks still open

Test the published listing in the RecompLauncher desktop client once available. Check sustained performance on other GPUs, additional career events and physical wheel calibration. Keep physical force feedback off until steering forces and motor stops are verified on hardware.

## Low Spec settings

See [Low Spec and single-core settings](docs/low-spec.md) for the two optional CPU profiles and a comparison procedure.

## Gamepad button swaps

Open **F1 → Change keys → Gamepad buttons**. On a controller, hold Select (Back) and press Start to open the quick menu. Use the D-pad to highlight a physical button, press the bottom face button to select it, then do the same for the second button. The two PS2 actions trade places. For example, swapping Bottom and Right moves Cross to the right face button and Circle to the bottom one.

The right face button or Esc cancels an unfinished swap. **Restore gamepad buttons** asks for confirmation. The quick menu always uses the original controls, even if you swap Cross and Circle. The game's own menus use your swapped buttons.

The four face buttons, both shoulders and both stick clicks share one layout across both ports. The game stores the layout as `pad_buttons` in `keys.ini`. Keyboard bindings, wheel calibration, analog triggers, Start, Select, D-pad and stick axes stay independent. The classic and racing trigger presets still work. With racing triggers, pressing the newly assigned Cross or Square overrides the corresponding partial trigger until you release the digital button.

The Back + LB and Back + RB shortcuts still use the physical shoulders for L2 and R2 in the racing preset.

### Windows setup recovery

Setup checks the pinned backend archive before unpacking it in a temporary directory. If Windows tar fails, setup retries with .NET. A previously interrupted backend missing required files is moved aside as `incomplete-*` in the same setup folder once the replacement is ready. This recovery leaves your game image and saves in place.

The folder of the patched sources is named after the archive and all patches, `backend-` on Windows, `linux-backend-` and `mac-backend-` with twelve digits. Setup removes other folders with such a name once the new build is ready. Under a link it touches nothing.

[RetroAchievements sign-in and race startup](docs/retroachievements.md)

The button layouts of controllers that SDL does not know come from the community's [SDL_GameControllerDB](https://github.com/mdqinc/SDL_GameControllerDB) at commit `70f82c2cf9390c3f0add552eb36b60d360c4f91d`, unchanged, under the [zlib licence](third_party/gamecontrollerdb/LICENSE).

The patch that hands over the vector unit's drawing data one instruction later (`kick-delay`) is by ripsnort, from [ps2-native-recomp](https://github.com/exoteric33/ps2-native-recomp) commit `ae0af58a`, with the follow-up `97be0401` by exoteric33 where it applies, both under the MIT licence. It was fitted to the pinned backend for Kaido Battle 2 and adjusted here to a neighbouring patch.

How the console finds the smaller levels of a texture (`mip-addresses`) was measured by TellowKrinkle, F0bes and refractionpcsx2 in [a PCSX2 discussion](https://github.com/PCSX2/pcsx2/discussions/5604). The patch follows their findings and contains no code from PCSX2.
