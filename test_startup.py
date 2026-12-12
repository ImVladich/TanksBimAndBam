import os
import runpy
import unittest
from pathlib import Path
from unittest.mock import patch


class StartupTest(unittest.TestCase):
    def test_menu(self):
        with patch.dict(os.environ, SDL_VIDEODRIVER="dummy", SDL_AUDIODRIVER="dummy"):
            import pygame

            self.addCleanup(pygame.quit)
            with patch.object(pygame.display, "flip", side_effect=StopIteration):
                with self.assertRaises(StopIteration):
                    runpy.run_path(str(Path(__file__).with_name("app_main.py")))
            self.assertEqual(pygame.display.get_surface().get_size(), (800, 600))
