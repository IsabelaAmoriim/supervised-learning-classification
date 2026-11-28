import numpy as np
import pandas as pd

from sklearn.base import clone
from sklearn.model_selection import StratifiedKFold, GridSearchCV
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    make_scorer, confusion_matrix, precision_recall_fscore_support
)

RANDOM_STATE = 42
OUTER_FOLDS = 5
INNER_FOLDS = 4
METRICS = ["accuracy", "precision_macro", "recall_macro", "f1_macro"]


def evaluate_model(estimator, X, y, param_grid=None, n_jobs=-1):
    """Evaluate a classifier using shared nested stratified cross-validation."""
    X = X.reset_index(drop=True)
    y = y.reset_index(drop=True)
    labels = sorted(y.unique())

    if y.value_counts().min() < OUTER_FOLDS:
        raise ValueError("Every class must have at least five instances.")

    scoring = {
        "accuracy": "accuracy",
        "precision_macro": make_scorer(
            precision_score, average="macro", labels=labels, zero_division=0
        ),
        "recall_macro": make_scorer(
            recall_score, average="macro", labels=labels, zero_division=0
        ),
        "f1_macro": make_scorer(
            f1_score, average="macro", labels=labels, zero_division=0
        )
    }

    outer_cv = StratifiedKFold(
        n_splits=OUTER_FOLDS, shuffle=True, random_state=RANDOM_STATE
    )

    predictions = np.empty_like(y.to_numpy())
    fold_ids = np.zeros(len(y), dtype=int)
    outer_rows = []
    inner_tables = []

    for fold, (train_idx, test_idx) in enumerate(outer_cv.split(X, y), start=1):
        X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
        y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]

        if param_grid is not None:
            if y_train.value_counts().min() < INNER_FOLDS:
                raise ValueError("Not enough instances for inner stratification.")

            inner_cv = StratifiedKFold(
                n_splits=INNER_FOLDS, shuffle=True, random_state=RANDOM_STATE
            )

            search = GridSearchCV(
                estimator=clone(estimator),
                param_grid=param_grid,
                scoring=scoring,
                refit="f1_macro",
                cv=inner_cv,
                n_jobs=n_jobs,
                error_score="raise"
            )
            search.fit(X_train, y_train)
            model = search.best_estimator_
            best_params = search.best_params_

            inner = pd.DataFrame(search.cv_results_)
            columns = ["params", "rank_test_f1_macro"]
            for metric in METRICS:
                columns.extend([f"mean_test_{metric}", f"std_test_{metric}"])
            inner = inner[columns].copy()
            inner.insert(0, "outer_fold", fold)
            inner["selected"] = False
            inner.loc[search.best_index_, "selected"] = True
            inner_tables.append(inner)
        else:
            model = clone(estimator).fit(X_train, y_train)
            best_params = {}

        y_pred = model.predict(X_test)
        predictions[test_idx] = y_pred
        fold_ids[test_idx] = fold

        row = {
            "fold": fold,
            "best_params": best_params,
            "accuracy": accuracy_score(y_test, y_pred),
            "precision_macro": precision_score(
                y_test, y_pred, average="macro", labels=labels, zero_division=0
            ),
            "recall_macro": recall_score(
                y_test, y_pred, average="macro", labels=labels, zero_division=0
            ),
            "f1_macro": f1_score(
                y_test, y_pred, average="macro", labels=labels, zero_division=0
            )
        }
        outer_rows.append(row)

    outer_results = pd.DataFrame(outer_rows)
    summary = outer_results[METRICS].agg(["mean", "std"]).T

    matrix = pd.DataFrame(
        confusion_matrix(y, predictions, labels=labels),
        index=pd.Index(labels, name="Actual"),
        columns=pd.Index(labels, name="Predicted")
    )

    precision, recall, f1, support = precision_recall_fscore_support(
        y, predictions, labels=labels, zero_division=0
    )
    class_report = pd.DataFrame({
        "precision": precision, "recall": recall,
        "f1_score": f1, "support": support
    }, index=pd.Index(labels, name="Class"))

    return {
        "outer_results": outer_results,
        "summary": summary,
        "inner_results": (
            pd.concat(inner_tables, ignore_index=True)
            if inner_tables else pd.DataFrame()
        ),
        "confusion_matrix": matrix,
        "class_report": class_report,
        "predictions": pd.DataFrame({
            "fold": fold_ids, "actual": y, "predicted": predictions
        })
    }
