import unittest
from src.main import create_app

class TestMain(unittest.TestCase):
    def setUp(self):
        self.app = create_app()

    def test_app_creation(self):
        self.assertIsNotNone(self.app)

    def test_window_title(self):
        self.assertEqual(self.app.title(), "Hello World App")

    def test_label_text(self):
        label = self.app.nametowidget("label")
        self.assertEqual(label.cget("text"), "Hello, World!")

if __name__ == "__main__":
    unittest.main()