"""python -m unittest discover tools"""
import json
import unittest

from check import SNAPSHOT, check_command, commands, same_as_default

DATA = json.loads(SNAPSHOT.read_text(encoding="utf-8"))


def problems(line, **extra):
    errors = []
    for cmd in commands(line):
        check_command(cmd, {**DATA, **extra}, "test", errors)
    return errors


class CheckTest(unittest.TestCase):
    def test_good_lines(self):
        for line in ("fps_max 0", 'bind "mwheeldown" "+jump"', 'bind "h" "incrementvar volume 0 0.5 0.5"', "// text"):
            self.assertEqual(problems(line), [], line)

    def test_one_key_with_several_actions(self):
        for line in ('bind "n" "+jump; -attack"', 'bind "a" "-right; +left"', 'bind "mouse3" "+jump;+duck"'):
            self.assertTrue(any("several" in p for p in problems(line)), line)

    def test_unknown_locked_and_out_of_range(self):
        self.assertIn("is not in tools/cvars.json", problems("cl_updaterate 128")[0])
        self.assertIn("needs a number", problems("viewmodel_fov wide")[0])
        self.assertIn("cheat or developer", problems("r_drawparticles 0", locked=["r_drawparticles"])[0])
        self.assertIn("outside", problems("viewmodel_fov 54")[0])

    def test_default_values(self):
        self.assertTrue(same_as_default(["fps_max", "400"], DATA))  # gameinfo.gi, not the engine's 120
        self.assertFalse(same_as_default(["fps_max", "300"], DATA))


if __name__ == "__main__":
    unittest.main()
