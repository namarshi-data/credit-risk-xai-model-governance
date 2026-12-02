"""Project path constants, re-exported from ``credit_risk.config``.

``credit_risk.config`` is the single source of truth for paths; this module keeps the
shorter import path available.
"""

from credit_risk.config import (
    CONFIG_DIR,
    DATA_DIR,
    FIGURES_DIR,
    GOVERNANCE_DIR,
    HTML_REPORTS_DIR,
    INTERIM_DATA_DIR,
    MODEL_ARTIFACTS_DIR,
    PROCESSED_DATA_DIR,
    PROJECT_ROOT,
    RAW_DATA_DIR,
    REPORTS_DIR,
    TABLES_DIR,
)

__all__ = [
    "CONFIG_DIR",
    "DATA_DIR",
    "FIGURES_DIR",
    "GOVERNANCE_DIR",
    "HTML_REPORTS_DIR",
    "INTERIM_DATA_DIR",
    "MODEL_ARTIFACTS_DIR",
    "PROCESSED_DATA_DIR",
    "PROJECT_ROOT",
    "RAW_DATA_DIR",
    "REPORTS_DIR",
    "TABLES_DIR",
]
