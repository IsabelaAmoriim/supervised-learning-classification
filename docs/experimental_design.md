# Experimental Design

## 1. Evaluation Strategy

The proposed experimental protocol uses Stratified 5-Fold Cross-Validation to evaluate and compare the classification algorithms.

## 2. Methodological Rationale

The Yeast dataset presents a relatively limited number of instances and substantial class imbalance.

Stratified cross-validation was selected to preserve approximately the original class distribution across folds and reduce dependence on a single training and testing split.

Five folds were selected because the least represented class contains only five instances. A larger number of folds would prevent this class from being represented in every validation fold.

## 3. Alternatives Considered

| Method | Limitation |
|---|---|
| Holdout | High dependence on a single data partition. |
| Random Subsampling | Uneven participation of instances in evaluation subsets. |
| Standard K-Fold | Does not explicitly preserve class proportions. |
| Leave-One-Out | Higher computational cost. |
| 10-Fold Cross-Validation | Insufficient minority-class instances for representation in every fold. |

## 4. Experimental Configuration

| Parameter | Value |
|---|---|
| Cross-validation method | Stratified K-Fold |
| Number of folds | 5 |
| Shuffle | True |
| Random state | 42 |
| Minimum configurations per algorithm | 2 |

All classifiers will be evaluated using identical cross-validation partitions and evaluation metrics.

## 5. Data Leakage Prevention

Preprocessing operations that estimate parameters from data must be fitted exclusively on the training subset of each fold.

Scikit-learn pipelines will be used where appropriate to integrate preprocessing and model training.

## 6. Reproducibility

The experimental protocol will use fixed random seeds, documented hyperparameter configurations, consistent data partitions, and recorded software dependencies.

## 7. Limitations

Despite stratification, extremely rare classes may produce unstable class-specific performance estimates.

Performance estimates used for hyperparameter selection may also be optimistically biased. Nested cross-validation could provide a more rigorous evaluation of the model selection procedure.

## Status

Proposed experimental protocol, subject to verification during implementation.
