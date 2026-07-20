import unittest
from student_manager import StudentManager


class TestStudentManager(unittest.TestCase):

    def setUp(self):
        self.manager = StudentManager()

    def test_validate_id(self):
        self.assertTrue(self.manager.validate_id("101"))
        self.assertFalse(self.manager.validate_id("ABC"))

    def test_validate_name(self):
        self.assertTrue(self.manager.validate_name("Ali"))
        self.assertFalse(self.manager.validate_name(""))

    def test_validate_age(self):
        self.assertTrue(self.manager.validate_age("20"))
        self.assertFalse(self.manager.validate_age("150"))
        self.assertFalse(self.manager.validate_age("abc"))


if __name__ == "__main__":
    unittest.main()