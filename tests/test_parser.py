import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.parser import format_errors, parse_document  # noqa: E402


class ParserTest(unittest.TestCase):
    VALID_DECLARATIONS = (
        "var z complex128 = 3 + 4i",
        "var a complex64 = 2.5 - 1.5i",
        "var b complex128 = 5i",
        "var c complex64 = -3 + 2i",
        "var i complex64 = 1i",
    )

    def test_report_examples_are_valid(self):
        for declaration in self.VALID_DECLARATIONS:
            with self.subTest(declaration=declaration):
                self.assertEqual(parse_document(declaration), [])

    def test_example_file_shape_is_valid(self):
        source = (
            "package examples\n"
            "\n"
            "// допустимые объявления\n"
            "var z complex128 = 3 + 4i\n"
            "var a complex64 = 2.5 - 1.5i\n"
            "var b complex128 = 5i\n"
            "var c complex64 = -3 + 2i\n"
        )
        self.assertEqual(parse_document(source), [])

    def test_invalid_declaration_reports_position(self):
        errors = parse_document("var z complex128 = 3 + 4")
        self.assertEqual(len(errors), 1)
        self.assertEqual((errors[0].line, errors[0].column), (1, 24))
        self.assertIn("завершающий символ «i»", errors[0].message)
        self.assertIn("Строка 1, столбец 25", format_errors(errors)[0])

    def test_error_recovery_continues_with_next_line(self):
        source = "var bad complex128 = 3 + 4\nvar z complex128 = 3 + 4i\n"
        errors = parse_document(source)
        self.assertEqual(len(errors), 1)
        self.assertEqual(errors[0].line, 1)

    def test_empty_document_is_not_a_declaration(self):
        errors = parse_document("")
        self.assertEqual(len(errors), 1)
        self.assertIn("хотя бы одно объявление", errors[0].message)

    def test_unsupported_number_forms_are_rejected(self):
        for declaration in (
            "var z complex128 = .5i",
            "var z complex128 = 5.i",
            "var z complex128 = 1e3i",
            "var z complex32 = 1i",
        ):
            with self.subTest(declaration=declaration):
                self.assertTrue(parse_document(declaration))


if __name__ == "__main__":
    unittest.main()
