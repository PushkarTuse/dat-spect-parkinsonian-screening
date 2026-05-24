"""Classical image-feature baselines for NTUA backup experiments."""

from __future__ import annotations

from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def make_logistic_regression_baseline(random_state: int = 42) -> Pipeline:
    """Create a leakage-safe logistic regression pipeline for handcrafted features."""

    return Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
            (
                "classifier",
                LogisticRegression(
                    max_iter=2000,
                    class_weight="balanced",
                    random_state=random_state,
                ),
            ),
        ]
    )


def make_random_forest_baseline(random_state: int = 42) -> Pipeline:
    """Create a random forest baseline for handcrafted image features."""

    return Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            (
                "classifier",
                RandomForestClassifier(
                    n_estimators=300,
                    class_weight="balanced",
                    random_state=random_state,
                    n_jobs=1,
                ),
            ),
        ]
    )


def make_image_feature_baselines(random_state: int = 42) -> dict[str, Pipeline]:
    """Return the supported NTUA handcrafted-feature baseline models."""

    return {
        "logistic_regression": make_logistic_regression_baseline(random_state=random_state),
        "random_forest": make_random_forest_baseline(random_state=random_state),
    }
