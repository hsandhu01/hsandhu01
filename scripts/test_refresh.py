import datetime
import unittest

import refresh


class RefreshTests(unittest.TestCase):
    def test_activity_dedupes_repos_skips_profile_repo_and_caps_at_four(self):
        events = [
            {"type": "PushEvent", "repo": {"name": "hsandhu01/hsandhu01"}, "created_at": "2026-12-04T10:00:00Z"},
            {"type": "PushEvent", "repo": {"name": "hsandhu01/a"}, "created_at": "2026-12-04T09:00:00Z"},
            {"type": "PushEvent", "repo": {"name": "hsandhu01/a"}, "created_at": "2026-12-03T09:00:00Z"},
            {"type": "WatchEvent", "repo": {"name": "hsandhu01/b"}, "created_at": "2026-12-03T09:00:00Z"},
        ] + [
            {"type": "CreateEvent", "repo": {"name": f"hsandhu01/r{i}"}, "created_at": "2026-12-01T00:00:00Z"}
            for i in range(5)
        ]
        lines = refresh.activity_block(events).splitlines()
        self.assertEqual(len(lines), 4)
        self.assertEqual(lines[0], "- 2026-12-04 · Pushed code in [hsandhu01/a](https://github.com/hsandhu01/a)")
        self.assertFalse(any("hsandhu01/hsandhu01" in line or "hsandhu01/b" in line for line in lines))

    def test_activity_empty(self):
        self.assertIn("No recent public", refresh.activity_block([]))

    def test_every_experiment_keeps_a_demo_and_an_inspect_link(self):
        start = datetime.date(2026, 1, 1)
        blocks = {refresh.experiment_block(start + datetime.timedelta(weeks=w)) for w in range(6)}
        self.assertEqual(len(blocks), len(refresh.EXPERIMENTS))
        for block in blocks:
            self.assertIn("Enter the experiment ↗", block)
            self.assertIn("Inspect", block)
            self.assertNotIn("chatgpt.site", block)

    def test_replace_block_is_exact(self):
        text = "a\n<!-- X:START -->\nold\n<!-- X:END -->\nb"
        self.assertEqual(refresh.replace_block(text, "X", r"new \1"), "a\n<!-- X:START -->\nnew \\1\n<!-- X:END -->\nb")
        with self.assertRaises(RuntimeError):
            refresh.replace_block("no markers", "X", "new")


if __name__ == "__main__":
    unittest.main()
