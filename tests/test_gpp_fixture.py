import unittest

from tools.gpp_fixture_check import check_fixture


class GppFixtureTests(unittest.TestCase):
    def test_present(self) -> None:
        self.assertEqual(check_fixture("present"), {"legacy_password_attribute_present": True, "count": 1})

    def test_absent(self) -> None:
        self.assertEqual(check_fixture("absent")["count"], 0)

    def test_empty(self) -> None:
        self.assertFalse(check_fixture("empty")["legacy_password_attribute_present"])

    def test_unknown(self) -> None:
        with self.assertRaises(ValueError):
            check_fixture("external")


if __name__ == "__main__":
    unittest.main()
