from pathlib import Path
import os
import runpy
import tempfile
import unittest

retry = runpy.run_path(str(Path(__file__).with_name("Run-PreparedWindows.py")))["retry_presentation"]


class DisplayRetryTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.logs = Path(tmp.name)
        self.session = self.logs / "ps2run_2026-12-22_01-02-03.log"
        self.header = b"[window] presenting through WebGPU\n"
        self.stall = b"[present] submitting and presenting a picture took 8773 ms (slow 1)\n"
        self.session.write_bytes(self.header + self.stall)

    def test_long_race_and_explicit_renderer(self):
        self.session.write_bytes(self.header + b"x\n"*160000 + self.stall + b"y\n"*300000)
        env = {"PS2_SCALE": "4", "PS2_GPU_BACKEND": "vulkan"}
        self.assertTrue(retry(self.logs, env))
        self.assertEqual(env["PS2_GPU_BACKEND"], "vulkan")
        self.assertEqual(env["PS2_SDL_RENDERER"], "1")
        self.assertEqual(env["SDL_RENDER_DRIVER"], "direct3d11")
        for override in ({"PS2_SCALE": "8"}, {"PS2_SCALE": "6"}, {"SDL_RENDER_DRIVER": "opengl"},
                         {"PS2_SDL_RENDERER": "0"}):
            self.assertFalse(retry(self.logs, override))

    def test_no_retry_loop(self):
        os.utime(self.session, (1000000, 1000000))
        newer = self.logs / "runner-20261222-012300.stderr.log"
        for data in (self.header, self.header.replace(b"WebGPU", b"SDL") + self.stall,
                     self.header + self.stall.replace(b"8773", b"999")):
            newer.write_bytes(data)
            self.assertFalse(retry(self.logs, {}))
        newer.write_bytes(self.header + self.stall)
        self.assertTrue(retry(self.logs, {}))
