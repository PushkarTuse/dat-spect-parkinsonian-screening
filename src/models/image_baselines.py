"""Classical image-feature baselines for NTUA backup experiments."""

from __future__ import annotations

from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def make_logistic_regression_baseline(
    random_state: int = 42,
    class_weight: str | dict | None = "balanced",
    max_iter: int = 1000,
) -> Pipeline:
    """Create a leakage-safe logistic regression pipeline for handcrafted features."""

    return Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
            (
                "classifier",
                LogisticRegression(
                    max_iter=max_iter,
                    class_weight=class_weight,
                    random_state=random_state,
                ),
            ),
        ]
    )


def make_random_forest_baseline(
    random_state: int = 42,
    n_estimators: int = 300,
    class_weight: str | dict | None = "balanced",
    max_depth: int | None = None,
) -> Pipeline:
    """Create a random forest baseline for handcrafted image features."""

    return Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            (
                "classifier",
                RandomForestClassifier(
                    n_estimators=n_estimators,
                    class_weight=class_weight,
                    random_state=random_state,
                    max_depth=max_depth,
                    n_jobs=1,
                ),
            ),
        ]
    )


def make_image_feature_baselines(
    random_state: int = 42,
    model_config: dict | None = None,
) -> dict[str, Pipeline]:
    """Return the supported NTUA handcrafted-feature baseline models."""

    model_config = model_config or {}
    logistic_config = model_config.get("logistic_regression", {})
    forest_config = model_config.get("random_forest", {})

    return {
        "logistic_regression": make_logistic_regression_baseline(
            random_state=random_state,
            class_weight=logistic_config.get("class_weight", "balanced"),
            max_iter=int(logistic_config.get("max_iter", 1000)),
        ),
        "random_forest": make_random_forest_baseline(
            random_state=int(forest_config.get("random_state", random_state)),
            n_estimators=int(forest_config.get("n_estimators", 300)),
            class_weight=forest_config.get("class_weight", "balanced"),
            max_depth=forest_config.get("max_depth"),
        ),
    }


def fit_predict_model(
    model: Pipeline,
    model_name: str,
    train_df,
    eval_df,
    feature_columns: list[str],
    label_column: str = "diagnosis_binary",
):
    """Fit a model and return image-level prediction records."""

    model.fit(train_df[feature_columns], train_df[label_column].astype(int))
    probabilities = model.predict_proba(eval_df[feature_columns])[:, 1]
    predictions = (probabilities >= 0.5).astype(int)

    output = eval_df.copy()
    output["model_name"] = model_name
    output["y_true"] = output[label_column].astype(int)
    output["y_prob"] = probabilities
    output["y_pred"] = predictions
    return model, output
