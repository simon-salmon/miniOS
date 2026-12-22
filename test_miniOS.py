import io
import unittest
from unittest.mock import patch

import miniOS


class MiniOSTests(unittest.TestCase):
    def session(self, commands):
        entries = iter(commands + ["end"])

        def read(prompt):
            print(prompt)
            return next(entries)

        with patch("builtins.input", read), patch("sys.stdout", new_callable=io.StringIO) as out:
            miniOS.main()
            self.assertIsNone(next(entries, None))
            return out.getvalue()

    def test_commands(self):
        output = self.session([" OS.HELP ", "os.info", "os.sys", "os.settings",
                               "os.update", "os.clock", "os.clock.date", " ", "xyz"])
        for text in ["12 available commands", "20/12/26", "miniOS SYSTEM",
                     "ACCOUNT SETTINGS", "No updates found", "Goodbye, simon!", "'xyz'"]:
            self.assertIn(text, output)
        self.assertRegex(output, r"\d\d:\d\d:\d\d")
        self.assertRegex(output, r"\d\d\.\d\d\.\d{4}")
        self.assertEqual(output.count("Unknown command"), 1)

    def test_clear(self):
        for platform, expected in [("nt", "cls"), ("posix", "clear")]:
            with patch("os.name", platform), patch("os.system") as call:
                self.session(["os.clear"])
                call.assert_called_once_with(expected)

    def test_confirmation_resets(self):
        output = self.session(["os.user.change.password", "1234", "abc", "Test1234",
                               "Test1234", "os.user.change", "Test1234", "Hawk_1",
                               "Hawk_1", "os.user"])
        self.assertIn("Confirm the entered value (1 out of 3 tries)", output)
        self.assertIn("The user is Hawk_1.", output)

    def test_last_attempt(self):
        bad = ["x"] * 2
        output = self.session(["os.user.change"] + bad + ["1234"] + bad +
                              ["Hawk"] + bad + ["Hawk"])
        self.assertIn("Goodbye, Hawk!", output)

    def test_cancellation(self):
        bad = ["x"] * 3
        for seq in [bad, ["1234"] + bad, ["1234", "Hawk"] + bad]:
            output = self.session(["os.user.change"] + seq + ["os.user"])
            self.assertIn("Failed. Try again later.", output)
            self.assertIn("The user is simon.", output)

    def test_failed_password_change(self):
        output = self.session(["os.user.change.password", "1234", "Test1234"] +
                              ["x"] * 3 + ["os.user.change", "1234", "New", "New"])
        self.assertIn("Failed. Try again later.", output)
        self.assertIn("Goodbye, New!", output)

    def test_validation(self):
        for name in ["ab", "___", "a b", "a" * 17, "abc@"]:
            self.assertFalse(miniOS.validate_user(name))
        for name in ["a_1", "a" * 16]:
            self.assertTrue(miniOS.validate_user(name))
        for password in ["Ab1", "abcdefgh1", "ABCDEFGH1", "Abcdefgh"]:
            self.assertFalse(miniOS.validate_password(password))
        self.assertTrue(miniOS.validate_password("Test1234"))

    def test_invalid_username_retry(self):
        out = self.session(["os.user.change", "1234", "ab", "Hawk", "Hawk"])
        self.assertIn("Username must be", out)
        self.assertIn("Confirm the entered value (1 out of 3 tries)", out)
        self.assertIn("Goodbye, Hawk!", out)

    def test_headings(self):
        out = self.session(["os.info", "os.help", "os.update", "os.sys", "os.settings"])
        for title in ["INFORMATION", "0.2.1 BETA", "UPDATE", "SYSTEM", "SETTINGS"]:
            self.assertIn(("miniOS " + title).center(46), out.splitlines())
        self.assertIn("Maximum attempts: 3", out)
