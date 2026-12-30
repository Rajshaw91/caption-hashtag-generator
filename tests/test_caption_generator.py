import os
import subprocess
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from caption_generator import NICHES, generate_captions, topic_hashtag


class TestTopicHashtag(unittest.TestCase):
    def test_multi_word_topic(self):
        self.assertEqual(topic_hashtag("GTA gameplay"), "#gtagameplay")

    def test_punctuation_removed(self):
        self.assertEqual(topic_hashtag("Leg day!!"), "#legday")

    def test_empty_topic(self):
        self.assertIsNone(topic_hashtag("   "))


class TestGenerateCaptions(unittest.TestCase):
    def test_count_and_hashtags(self):
        results = generate_captions("GTA gameplay", niche="gaming",
                                    count=5, seed=1)
        self.assertEqual(len(results), 5)
        for caption, hashtags in results:
            self.assertIn("GTA gameplay", caption)
            self.assertEqual(len(hashtags), 5)
            self.assertEqual(hashtags[0], "#gtagameplay")
            self.assertTrue(all(h.startswith("#") for h in hashtags))

    def test_captions_are_distinct(self):
        results = generate_captions("summer dress", niche="fashion",
                                    count=8, seed=2)
        captions = [c for c, _ in results]
        self.assertEqual(len(set(captions)), 8)

    def test_keywords_become_hashtags(self):
        results = generate_captions("leg day", niche="fitness", count=3,
                                    keywords=["gym life"], seed=3)
        for _, hashtags in results:
            self.assertIn("#gymlife", hashtags)

    def test_all_niches_work(self):
        for niche in NICHES:
            results = generate_captions("test topic", niche=niche,
                                        count=2, seed=4)
            self.assertEqual(len(results), 2)

    def test_unknown_niche_raises(self):
        with self.assertRaises(ValueError):
            generate_captions("topic", niche="travel")

    def test_empty_topic_raises(self):
        with self.assertRaises(ValueError):
            generate_captions("  ", niche="general")

    def test_seed_is_reproducible(self):
        a = generate_captions("pizza night", niche="food", count=4, seed=7)
        b = generate_captions("pizza night", niche="food", count=4, seed=7)
        self.assertEqual(a, b)


class TestCli(unittest.TestCase):
    def test_cli_run(self):
        script = os.path.join(os.path.dirname(__file__), "..",
                              "caption_generator.py")
        proc = subprocess.run(
            [sys.executable, script, "--topic", "GTA gameplay",
             "--niche", "gaming", "--count", "3", "--seed", "5"],
            capture_output=True, text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("GTA gameplay", proc.stdout)
        self.assertIn("#gtagameplay", proc.stdout)


if __name__ == "__main__":
    unittest.main()
