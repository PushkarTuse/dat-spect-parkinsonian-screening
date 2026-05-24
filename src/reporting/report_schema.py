"""Research report schema helpers.

Reports generated from this project must be framed as research screening
support, not clinical diagnosis.
"""

REQUIRED_REPORT_FIELDS = (
    "subject_id",
    "model_version",
    "prediction",
    "confidence",
    "uncertainty",
    "roi_contributions",
    "asymmetry_features",
    "severity_estimate",
    "limitations",
)


def validate_report_payload(payload: dict) -> list[str]:
    """Return missing fields from a report payload."""

    return [field for field in REQUIRED_REPORT_FIELDS if field not in payload]

