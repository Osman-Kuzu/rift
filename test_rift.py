import unittest

import rift


class RiftTest(unittest.TestCase):
    def test_reset_and_host(self):
        text = (
            "Please reset your password.\n"
            "https://accounts.example/reset?id=1\n"
        )
        out = rift.report(text)
        self.assertIn("rift: 1 host", out)
        self.assertIn("accounts.example", out)
        self.assertIn("asks: password reset", out)

    def test_no_links(self):
        out = rift.report("see you tomorrow\n")
        self.assertIn("rift: no links", out)
        self.assertIn("asks: none named", out)


if __name__ == "__main__":
    unittest.main()
