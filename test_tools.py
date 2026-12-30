import unittest
from render_option import change_contents
from exit_history import game_history, WIN_EXE


class RenderOptionTests(unittest.TestCase):
    def test_only_requested_key_changes(self):
        original = b"[OTHER]\r\nRenderingThread=ON\r\n[CPU]\r\n RenderingThread = ON \r\n"
        self.assertEqual(change_contents(original, b"OFF"),
                         original.replace(b" RenderingThread = ON ", b" RenderingThread = OFF "))

    def test_rejects_duplicate_and_invalid_option(self):
        with self.assertRaises(ValueError):
            change_contents(b"[CPU]\nRenderingThread=ON\nRenderingThread=OFF\n", b"OFF")
        with self.assertRaises(ValueError):
            change_contents(b"[CPU]\nRenderingThread=ON\n", b"YES")


class HistoryTests(unittest.TestCase):
    def test_matching_launch_and_exit(self):
        launch = f'[2000-01-01 01:00:00] AppID 1158850 adding PID 123 as a tracked process "{WIN_EXE}"'
        other_exit = '[2000-01-01 01:00:01] AppID 1158850 no longer tracking PID 999, exit code 1'
        ended = '[2000-01-01 01:00:02] AppID 1158850 no longer tracking PID 123, exit code 0'
        result = game_history("\n".join((launch, other_exit, ended)))
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0][:2], ["2000-01-01 01:00:00", "123"])
        self.assertIn("退出码 0", result[0][2])

    def test_no_matching_launch(self):
        self.assertEqual(game_history("unrelated text"), [])


if __name__ == "__main__":
    unittest.main()
