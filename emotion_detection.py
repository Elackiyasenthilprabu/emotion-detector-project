import unittest
from EmotionDetection import emotion_detector


class TestEmotionDetector(unittest.TestCase):
    """Unit tests for emotion detector."""

    def test_emotion_detector(self):
        result = emotion_detector("I am glad this happened")

        self.assertIsInstance(result, dict)


if __name__ == "__main__":
    unittest.main()
