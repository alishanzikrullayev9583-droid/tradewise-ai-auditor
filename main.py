
from dataclasses import dataclass


@dataclass
class TradeDocument:
    document_type: str
    document_number: str
    company_name: str
    total_amount: float


def audit_document(document):
    issues = []

    if not document.document_number:
        issues.append("Document number is missing.")

    if not document.company_name:
        issues.append("Company name is missing.")

    if document.total_amount <= 0:
        issues.append("Invalid document amount.")

    return {
        "document_type": document.document_type,
        "status": "PASS" if not issues else "REVIEW",
        "issues": issues
    }


if __name__ == "__main__":
    invoice = TradeDocument(
        document_type="Commercial Invoice",
        document_number="INV-001",
        company_name="Example Company",
        total_amount=1500.00
    )

    print(audit_document(invoice))
