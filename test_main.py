
import unittest

from main import TradeDocument, audit_document


class TestTradeDocument(unittest.TestCase):

    def test_valid_document(self):
        document = TradeDocument(
            "Invoice", "INV-001", "ABC Company", 1500.0
        )
        result = audit_document(document)

        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["issues"], [])

    def test_missing_document_number(self):
        document = TradeDocument(
            "Invoice", "", "ABC Company", 1500.0
        )
        result = audit_document(document)

        self.assertEqual(result["status"], "REVIEW")

    def test_missing_company_name(self):
        document = TradeDocument(
            "Invoice", "INV-002", "", 1500.0
        )
        result = audit_document(document)

        self.assertEqual(result["status"], "REVIEW")

    def test_invalid_amount(self):
        document = TradeDocument(
            "Invoice", "INV-003", "ABC Company", 0
        )
        result = audit_document(document)

        self.assertEqual(result["status"], "REVIEW")


if __name__ == "__main__":
    unittest.main()
