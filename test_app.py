import unittest
import app


class TestValidation(unittest.TestCase):

    def test_valid_id(self):
        self.assertTrue(app.validate_id("101"))

    def test_invalid_id(self):
        self.assertFalse(app.validate_id("ABC"))

    def test_valid_name(self):
        self.assertTrue(app.validate_name("Ali"))

    def test_invalid_name(self):
        self.assertFalse(app.validate_name(""))

    def test_valid_age(self):
        self.assertTrue(app.validate_age("22"))

    def test_invalid_age(self):
        self.assertFalse(app.validate_age("200"))

    def test_invalid_age_text(self):
        self.assertFalse(app.validate_age("abc"))


if __name__ == "__main__":
    unittest.main()