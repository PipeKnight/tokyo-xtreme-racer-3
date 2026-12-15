# Tokyo Xtreme Racer 3 for Windows

Local development build. Prepare a native runner from your own PlayStation 2 disc with [ps2-native-recomp](https://github.com/exoteric33/ps2-native-recomp/tree/157e1781de61c1b338986a8f6350024838c048f1). The launcher, patches and tests build on the R: Racing Evolution and WRC projects. Keep the game, generated code, cache, logs and memory cards in ignored local storage.

## Disc variants

PBPX_955.06 selects ENG.PSX with BUILD.ENG or RUS.PSX with BUILD.DAT. The selector reports PAL. The supplied language programs refer to SLUS-20831 saves. Their bytes differ from the standalone SLUS_208.31. Use `-DiscLanguage Russian` for both Prepare and Play to select the alternate program. English is the default. During Prepare the inspector stages only the requested game executable in the local build folder. Each program gets a separate cache. Use separate player directories when testing incompatible saves.

## First run

Use 64-bit PowerShell on Windows. Supply an extracted DVD ISO and keep it available for subsequent launches. If you have a compatible portable toolchain, add `-ToolsDirectory 'C:\path\to\portable'` to each command. Otherwise setup provisions tools locally.

~~~powershell
$disc = 'C:\Games\TXR3.iso'
.\scripts\Run-Windows.ps1 -Disc $disc -Mode Inspect
.\scripts\Run-Windows.ps1 -Disc $disc -Mode Prepare
.\scripts\Run-Windows.ps1 -Disc $disc -Mode Play -Direct
~~~

The inspector reads SYSTEM.CNF, the boot executable, BUILD.TOC, BUILD.DAT and MOV/MV1/SB01OP.PSS. It checks the MIPS ELF and compares the selected program bytes when reusing local runners. The checksum in the setup script authenticates the backend download only. An alternate layout with a different opening movie path needs separate review.

## Options and limitations

- Use `-ControllerLayout classic`, `racing-triggers` or `wheel`. The trigger layout maps RT and LT to pressure on Cross and Square. Face buttons remain available. Physical adaptive resistance is pending. With the racing layout, use the default keyboard R key for the original R2 input, or switch to classic to use the controller trigger for headlight challenges.
- F6 calibrates the wheel and pedals. Leave physical output disabled. For simulated PS2 USB feedback, set `$env:PS2_WHEEL_FFB = 'trace'` before launching with the wheel layout. This records requests without driving the motor.
- `-WindowSize 3440x1440`, `-Fullscreen`, `-Widescreen` and `-RenderScale 1` through `4` are separate controls. Widescreen requests 16:9. Wider windows retain the picture aspect. Expanded horizontal FOV is pending.
- The player directory defaults to `local/player`. Use a separate `-DataDirectory` for tests. The opening warm-up uses temporary state. Only the SLUS-20831 1.00 opening currently has a test route. Other revisions use live compilation.
- If the NVIDIA Direct3D 12 driver faults during preparation, setup tries Vulkan in a fresh directory. A successful Vulkan recovery records a local preference. An explicit `PS2_GPU_BACKEND` on a play command takes priority. A graphics fault while playing is not automatically retried.

## Checks

~~~powershell
python -B -m unittest discover -s scripts
$tools = 'C:\path\to\portable'
$native = 'C:\path\to\backend\build\native-txr3-slus-20831-0001'
.\scripts\Test-Controls.ps1 -NativeDirectory $native -ToolsDirectory $tools
~~~

The control checks use SDL virtual devices, guest pad responses and a mock motor. The test pauses the guest, verifies that input is suppressed and closes the menu before measuring pressure. The default quick menu selects Resume with A, so the test uses X to verify suppression and B to exit.

## Repeatable capture

After Prepare, run `.\scripts\Test-Route.ps1 -Disc $disc` with the same setup and tool directories. The script starts at frame zero in a fresh profile and counts blocking EE compilations during play. It checks for a clean stop and capture files. By default the profile starts cold. Add `-WithSetup` to run setup in another fresh profile first. Check the setup log for warm-up coverage on your disc revision. Inspect the frames manually. The script sends guest buttons directly. A successful capture says nothing about physical pedals or force feedback.

## Development checks on 15 December 2026

Windows x64, NVIDIA RTX 4070, headless Vulkan, 1×. These checks cover the supplied disc variants only. Separate cold builds shared development tools and backend source on this PC. The disc inspector selected only the intended game across five local images.

- The standalone disc reached Quest, purchased an Isuzu Piazza XS Turbo and entered the inner C1 from Kandabashi. Throttle and braking moved the car and brought it to rest. A separate traffic run reached Shibakoen. A close vehicle obscured the chase view during one stop.
- After returning to the garage, System → Save Game Data reported success on a new test card. A fresh process with a copy of that card and no snapshot selected Continue and restored the Isuzu, day 2 and 20,200 CP. This drive recorded zero battles.
- The multilingual disc built a separate English runner and reached Quest and the manufacturer selection screen. A separate 14,320-frame run with the Russian program on a new profile reached the localized course selection, Takebashi JCT at 58 mph, and a complete stop.
- The first standalone Direct3D 12 run hit an NVIDIA driver fault at frame 641. The Vulkan retry completed 1,500 frames. A separate cold profile completed on Direct3D 12. Repeating setup reused the cache.
- Pending game checks include rival challenges, saving a battle result, all three cities and visibility under heavy traffic.

Setup and unattended captures now start up to two VU compiler jobs at normal priority. Raising the priority of a compiler wrapper after launch can leave its child processes at low priority. Interactive play keeps the backend defaults.

### Release checks still open

- The virtual checks passed 62 classic, 64 racing, 22 wheel, 42 feedback and 38 motor assertions. Test partial throttle, braking, calibration, unplugging and reconnecting in a race. Keep physical feedback off until game commands are verified.
- Review audio, cold and warm frame times, display modes, 2× and ultrawide output on hardware. Check both graphics APIs and the integrated GPU.
- Test independent setup and recovery, package a portable EXE and matching Easy Setup ZIP, verify provenance and updates, then validate the RecompLauncher profile. No public release has been verified.
