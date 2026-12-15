# Tokyo Xtreme Racer 3 for Windows

Local development build. Prepare a native runner from your own PlayStation 2 disc with [ps2-native-recomp](https://github.com/exoteric33/ps2-native-recomp/tree/157e1781de61c1b338986a8f6350024838c048f1). The launcher, patches and tests build on the R: Racing Evolution and WRC projects. Keep the game, generated code, cache, logs and memory cards in ignored local storage.

## First run

Use 64-bit PowerShell on Windows. Supply an extracted DVD ISO and keep it available for subsequent launches. If you have a compatible portable toolchain, add `-ToolsDirectory 'C:\path\to\portable'` to each command. Otherwise setup provisions tools locally.

~~~powershell
$disc = 'C:\Games\TXR3.iso'
.\scripts\Run-Windows.ps1 -Disc $disc -Mode Inspect
.\scripts\Run-Windows.ps1 -Disc $disc -Mode Prepare
.\scripts\Run-Windows.ps1 -Disc $disc -Mode Play -Direct
~~~

The inspector reads SYSTEM.CNF, the boot executable, BUILD.TOC, BUILD.DAT and the opening movie entry. It checks the MIPS ELF and compares the boot bytes when reusing local runners. The checksum in the setup script authenticates the backend download only. An alternate layout with a different opening movie path needs separate review.

## Options and limitations

- Use `-ControllerLayout classic`, `racing-triggers` or `wheel`. The trigger layout maps RT and LT to pressure on Cross and Square. Face buttons remain available. Physical adaptive resistance is pending.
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

## Status on 15 December 2026

- SLUS-20831 1.00 NTSC built on Windows. The first Direct3D 12 run on an RTX 4070 failed in the NVIDIA driver at frame 641. The Vulkan retry completed 1,500 frames. A separate cold profile completed on Direct3D 12. Preparing again reused the cache.
- A headless Vulkan launch without a memory card reached the memory-card prompt. It loaded one translated EE window and eight vector programs from three libraries. The first run used a locally migrated Vulkan preference. The persistence logic is covered by a mocked driver failure test.
- The other TXR3 image identifies PBPX_955.06 and PAL in its boot configuration. Its gameplay remains untested.
- A 4,600-frame headless Vulkan run reached Quest, New Game and the opening movie. Reproduce the input with the following PowerShell command after preparation.

~~~powershell
.\scripts\Run-Windows.ps1 -Disc $disc -Mode Play -Direct -ControllerLayout racing-triggers -Headless -NoSave -FrameLimit 4600 -CaptureFrame 2100,3800,4520 -Press '800:cross:12','1250:cross:12','1600:start:12','1950:cross:12','2200:start:12','2660:start:12','3120:start:12','3720:cross:12','4090:cross:12'
~~~

- Open checks include a highway battle, input response under load, wheel calibration and feedback in traffic, all three cities, rival unlocks, audio, ultrawide output and save recovery after restart.
