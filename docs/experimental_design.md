# Experimental Design

## 1. Objective

The experimental design aims to ensure a fair, reproducible, and methodologically consistent comparison of four supervised classification algorithms:

- K-Nearest Neighbors (KNN)
- Decision Tree
- Random Forest
- Support Vector Machine (SVM)

All algorithms will be evaluated using the same dataset, experimental partitions, and evaluation metrics.

## 2. Dataset Preparation

The exploratory data analysis identified:

- 1,484 original instances.
- 22 additional occurrences of fully duplicated records.
- 1,462 instances after duplicate removal.
- Eight numerical predictive features.
- Ten target classes.
- No identified missing values.
- A class imbalance ratio of 88.8:1 after duplicate removal.

The protein identifier will be excluded from the predictive features.

All eight predictive features will initially be preserved.

No automatic outlier removal, imputation, dimensionality reduction, or feature selection will be performed.

Detailed evidence supporting these decisions is available in the exploratory data analysis notebook.

## 3. Evaluation Strategy

Nested Stratified Cross-Validation will be employed to separate hyperparameter selection from performance estimation.

### Outer Cross-Validation

- Method: Stratified K-Fold.
- Number of folds: 5.
- Shuffle: True.
- Random state: 42.
- Purpose: Performance estimation.

### Inner Cross-Validation

- Method: Stratified K-Fold.
- Number of folds: 4.
- Shuffle: True.
- Random state: 42.
- Purpose: Hyperparameter and preprocessing configuration selection.
- Selection criterion: Macro F1-score.

The number of folds was established considering the limited representation of the ERL class, which contains only five instances.

Each outer training partition contains four ERL instances, allowing four-fold stratified inner cross-validation.

## 4. Data Leakage Prevention

All data-dependent preprocessing operations must be fitted exclusively on the corresponding training partitions.

This includes:

- Feature scaling.
- Feature selection, if investigated.
- Resampling, if investigated.
- Hyperparameter optimization.

Scikit-learn pipelines will be employed when appropriate to ensure that transformations are consistently applied within the cross-validation procedure.

Outer test partitions must not be used to select hyperparameters.

Fully duplicated records will be removed before generating the experimental partitions.

## 5. Hyperparameter Investigation

Each classification algorithm must be evaluated using at least two hyperparameter configurations.

Candidate configurations will be compared using inner cross-validation.

The selected configuration will be refitted on the corresponding outer training partition and evaluated on the outer test partition.

Inner validation results and selected configurations will be recorded to support the discussion of hyperparameter effects.

## 6. Evaluation Metrics

Primary metric:

- Macro F1-score.

Complementary metrics:

- Accuracy.
- Macro Precision.
- Macro Recall.

Additional evaluation:

- Class-specific precision, recall, F1-score, and support.
- Confusion matrices.
- Mean and standard deviation across outer folds.

Macro averaging was selected because all localization classes are considered relevant to the comparative objective, regardless of their frequency.

## 7. Baseline Model

A DummyClassifier using the most frequent strategy will be evaluated using the same outer cross-validation partitions.

The baseline will establish a reference for assessing whether the classification algorithms learn meaningful predictive patterns.

## 8. Reproducibility and Fair Comparison

All group members must use:

- The same source dataset.
- The same duplicate-removal procedure.
- The same ordering of instances.
- The same predictive features.
- The same outer and inner partitioning strategies.
- The same evaluation metrics.
- The same random seed.

Algorithm-specific preprocessing and hyperparameters may differ when methodologically justified.

## 9. Limitations

The ERL class contains only five instances, limiting the reliability of minority-class performance estimates.

The exploratory analysis was conducted on the complete dataset. Consequently, the experimental design was informed by observations from the available data and does not constitute a completely independent external validation.

Identical feature vectors associated with distinct protein identifiers are initially preserved. Their potential influence on performance estimation should be acknowledged.

Although nested cross-validation separates hyperparameter selection from outer-fold evaluation, selecting the final algorithm family based on the comparative results may introduce additional selection optimism.

External validation on an independent dataset would be necessary to strengthen conclusions regarding generalization.

## 10. Supporting Documentation

- [Dataset Investigation](../notebooks/00_dataset_investigation.ipynb)
- [Problem Statement](problem_statement.md)
- [Evaluation Metrics](evaluation_metrics.md)
