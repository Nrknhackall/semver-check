import unittest

from semver_check import compare, parse_version


class SemVerTests(unittest.TestCase):
    def test_core_components_numeric(self):
        self.assertEqual(compare(parse_version("1.10.0"), parse_version("1.9.9")), 1)

    def test_release_greater_than_prerelease(self):
        self.assertEqual(compare(parse_version("1.0.0"), parse_version("1.0.0-rc.1")), 1)

    def test_prerelease_numeric_identifiers(self):
        self.assertEqual(compare(parse_version("1.0.0-alpha.10"), parse_version("1.0.0-alpha.2")), 1)

    def test_numeric_identifier_lower_than_text(self):
        self.assertEqual(compare(parse_version("1.0.0-1"), parse_version("1.0.0-alpha")), -1)

    def test_prerelease_length_precedence(self):
        self.assertEqual(compare(parse_version("1.0.0-alpha.1"), parse_version("1.0.0-alpha")), 1)

    def test_build_metadata_ignored(self):
        self.assertEqual(compare(parse_version("1.0.0+one"), parse_version("1.0.0+two")), 0)

    def test_standard_prerelease_sequence(self):
        values = ["1.0.0-alpha", "1.0.0-alpha.1", "1.0.0-alpha.beta", "1.0.0-beta", "1.0.0-beta.2", "1.0.0-beta.11", "1.0.0-rc.1", "1.0.0"]
        for before, after in zip(values, values[1:]):
            self.assertEqual(compare(parse_version(before), parse_version(after)), -1)

    def test_leading_zero_core_rejected(self):
        with self.assertRaises(ValueError):
            parse_version("01.0.0")

    def test_leading_zero_numeric_prerelease_rejected(self):
        with self.assertRaises(ValueError):
            parse_version("1.0.0-alpha.01")

    def test_invalid_identifier(self):
        with self.assertRaises(ValueError):
            parse_version("1.0.0-!bad")


if __name__ == "__main__":
    unittest.main()
