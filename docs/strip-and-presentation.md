# Wide strips and presentation stalls

## Torn strips, bright seams and flashes

Up to v1.0.3 three repairs guessed at spoiled corners in wide pictures: strip lighting, strip endpoints and the fallback for corners
without an intact copy. A fourth workaround dropped triangles of the rival's car in the chase view (`PS2_TXR3_CAMERA_GUARD`).

They had one cause. The vector unit starts a drawing packet with XGKICK, and the console reads the packet one instruction later. The
backend read it at once, so the last value the game wrote into the packet was missing and one corner of a strip kept old data. The
kick-delay patch waits for that instruction. The patch `no-strip-repairs` takes the three repairs out again. The camera workaround stays
in place, is off by default, and 1 switches it on for comparison. The history of this file holds the old description and its test.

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
