# Wide strips and presentation stalls

## Strip endpoint regression

Run `python tests/strip_lighting.py clang++` with the compiler runtime
available. The test compiles both installed guards. It checks a neutral
strip and a darker seam where the later vertex is the bad one. The
filter requires matching draw state, endpoint position, S and Q,
five matching alpha bytes and exactly one mismatching alpha byte.
A flat neutral strip also requires equal T. Across a vertical seam the
other edge must agree and the intact endpoint must be dark. Two
unreliable copies do not provide a trustworthy colour.

Restore the same Takebashi checkpoint at 12446, hold Cross at 12452,
use the wide camera and capture 12448, 12472, 12533, 13096, 13190,
13200, 13214 and 14092. In a 19-pair native-scale comparison the largest
visible difference was six channel levels. The original Takebashi
reference frames remained identical. The records demonstrate bad input
in both directions. The sample did not capture a large visible flash.
Keep investigating sharp transient colours, including cases with no
intact adjacent copy.

## Windows presentation

An intermittent 8,773 ms Vulkan presentation at 13206 caused 8.53 s
of missing device audio. That pause did not recur on every replay.
For a prepared Windows installation at 1×–4×, a previous WebGPU
presentation stall of at least one second triggers one launch using SDL
D3D11 presentation. It leaves GPU rendering and the save alone.
Explicit `--presentation standard` or `--presentation sdl` wins.
Low Spec, headless and 6×/8× skip this recovery.

On a local RTX 4070 the SDL run at native scale averaged 59.97 FPS,
with no dry audio and a 16.85 ms maximum. At 4× with a 3840×2160 window
Vulkan averaged 59.98 FPS and SDL 59.83. At 8× the internal raster
was 5120×3584. Vulkan averaged 46.10 FPS and Direct3D 12 averaged
40.70. Sound stretched on both. For that workload try 4× first.
These are short tests on one machine, with a warm cache.
