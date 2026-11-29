
# Yeast Protein Localization Classification

## Overview

This project presents a comparative study of supervised machine learning algorithms for predicting protein subcellular localization using the Yeast dataset from the UCI Machine Learning Repository.

The study investigates multiclass classification, class imbalance, data preprocessing, hyperparameter optimization, and model evaluation through a standardized experimental protocol.

## Academic Context

- **University:** Federal University of Uberlândia (UFU), Brazil
- **Program:** Information Systems
- **Course:** Data Science I
- **Professor:** Elaine Ribeiro Faria
- **Year:** 2026

## Authors

- Isabela Amorim de Paula
- Clara Magalhães dos Santos
- Erick Antunes Raposo

## Dataset

| Characteristic | Description |
|---|---|
| Dataset | Yeast |
| Source | UCI Machine Learning Repository |
| Original instances | 1,484 |
| Instances after preprocessing | 1,462 |
| Predictive features | 8 |
| Classes | 10 |
| Missing values | None |
| Removed duplicate records | 22 |
| Class imbalance ratio after preprocessing | 88.8:1 |
| Task | Multiclass classification |

Dataset: https://archive.ics.uci.edu/dataset/110/yeast

DOI: https://doi.org/10.24432/C5KG68

## Research Objectives

- Investigate the characteristics and limitations of the dataset.
- Identify and address data quality issues.
- Evaluate different preprocessing strategies.
- Compare four supervised classification algorithms.
- Investigate the influence of hyperparameters and class imbalance.
- Analyze classification errors and class-specific performance.
- Ensure consistency and reproducibility of the experimental methodology.

## Classification Algorithms

The following algorithms were evaluated:

- K-Nearest Neighbors (KNN)
- Decision Tree
- Random Forest
- Support Vector Machine (SVM)

A majority-class Dummy Classifier was also implemented as a baseline.

## Experimental Methodology

All classifiers were evaluated using a shared experimental protocol.

- Nested stratified cross-validation
- 5 outer folds for performance evaluation
- 4 inner folds for hyperparameter selection
- Grid search for hyperparameter optimization
- F1-macro as the primary selection metric
- Random seed: 42
- Identical outer partitions across classifiers
- Training-only fitting of preprocessing transformations

### Hyperparameter Search

| Algorithm | Candidate configurations |
|---|---:|
| KNN | 18 |
| Decision Tree | 48 |
| Random Forest | 48 |
| SVM | 36 |
| **Total** | **150** |

An additional exploratory experiment evaluated 36 KNN configurations, including different distance metrics.

### Evaluation Metrics

- Accuracy
- Macro Precision
- Macro Recall
- Macro F1-score
- Confusion Matrix
- Per-class Precision, Recall and F1-score

## Experimental Results

The following results represent the mean performance across the five outer cross-validation folds.

| Classifier | Accuracy | Precision (Macro) | Recall (Macro) | F1 (Macro) |
|---|---:|---:|---:|---:|
| KNN | 0.5930 | **0.6041** | **0.5825** | **0.5820** |
| Random Forest | **0.6094** | 0.5952 | 0.5734 | 0.5672 |
| SVM | 0.6060 | 0.6020 | 0.5534 | 0.5619 |
| Decision Tree | 0.5233 | 0.4515 | 0.4709 | 0.4516 |
| Baseline | 0.3037 | 0.0304 | 0.1000 | 0.0466 |

### F1-macro Performance

| Classifier | Mean | Standard deviation |
|---|---:|---:|
| KNN | 0.5820 | 0.0379 |
| Random Forest | 0.5672 | 0.0549 |
| SVM | 0.5619 | 0.0702 |
| Decision Tree | 0.4516 | 0.0522 |
| Baseline | 0.0466 | 0.0002 |

## Key Findings

- All four supervised classifiers outperformed the majority-class baseline.
- KNN achieved the highest mean F1-macro, macro precision, and macro recall.
- Random Forest achieved the highest mean accuracy.
- Distance-weighted voting improved KNN performance within the evaluated configurations.
- Balanced class weighting improved the mean inner-validation performance of Decision Tree and Random Forest.
- The RBF kernel was selected in all five outer folds for SVM.
- Confusion between CYT and NUC was a recurring classification error.
- The VAC class remained particularly difficult to recognize.
- The observed differences between KNN, Random Forest, and SVM do not establish statistical superiority.

Considering F1-macro as the primary evaluation metric, KNN was identified as the recommended candidate among the evaluated classifiers.

## Repository Structure

```text
supervised-learning-classification/
├── data/
│   ├── yeast.data
│   └── yeast.names
├── docs/
│   ├── ai_usage.md
│   ├── evaluation_metrics.md
│   ├── experimental_design.md
│   └── problem_statement.md
├── notebooks/
│   ├── 00_dataset_investigation.ipynb
│   ├── 01_baseline.ipynb
│   ├── 03_knn.ipynb
│   ├── 04_decision_tree.ipynb
│   ├── 05_random_forest.ipynb
│   ├── 06_svm.ipynb
│   ├── 07_model_evaluation.ipynb
│   └── trabalho_cd1.ipynb
├── results/
│   ├── baseline/
│   ├── knn/
│   ├── decision_tree/
│   ├── random_forest/
│   └── svm/
├── src/
│   ├── preprocessing.py
│   └── evaluation.py
└── README.md
```

## Notebooks

| Notebook | Description |
|---|---|
| [Dataset Investigation](notebooks/00_dataset_investigation.ipynb) | Exploratory data analysis and preprocessing decisions |
| [Baseline](notebooks/01_baseline.ipynb) | Majority-class reference classifier |
| [KNN](notebooks/03_knn.ipynb) | KNN implementation and experimental analysis |
| [Decision Tree](notebooks/04_decision_tree.ipynb) | Decision Tree implementation and experimental analysis |
| [Random Forest](notebooks/05_random_forest.ipynb) | Random Forest implementation and experimental analysis |
| [SVM](notebooks/06_svm.ipynb) | SVM implementation and experimental analysis |
| [Model Evaluation](notebooks/07_model_evaluation.ipynb) | Comparative evaluation and verification of exported results |

The `trabalho_cd1.ipynb` notebook contains preliminary exploratory work.

## Project Documentation

- [Research Problem and Biological Background](docs/problem_statement.md)
- [Experimental Design](docs/experimental_design.md)
- [Evaluation Metrics and Methodological Rationale](docs/evaluation_metrics.md)
- [Generative AI Usage Declaration](docs/ai_usage.md)

## Technologies

- Python
- NumPy
- pandas
- Matplotlib
- scikit-learn
- Jupyter Notebook
- Google Colaboratory
- Git and GitHub

## Reproducing the Experiments

Clone the repository:

```bash
git clone https://github.com/IsabelaAmoriim/supervised-learning-classification.git
cd supervised-learning-classification
```

Install the main dependencies:

```bash
pip install numpy pandas matplotlib scikit-learn
```

Open the notebooks in Jupyter Notebook or Google Colaboratory.

Follow the setup instructions in each notebook to load the shared Python modules and execute the experiments.

The exported experimental results are available in the `results/` directory.

The model evaluation notebook loads the exported results, verifies experimental consistency, recalculates evaluation metrics, and presents the final comparison.

Exact numerical reproducibility may depend on the library versions and execution environment.

## Limitations and Future Work

- Severe class imbalance and limited minority-class samples.
- Overlapping feature distributions.
- Identical feature vectors associated with distinct protein identifiers.
- Absence of independent external validation.
- Limited hyperparameter search space.
- Absence of formal statistical comparisons between classifiers.

Future investigations may explore alternative resampling strategies, cost-sensitive learning, feature engineering, feature ablation, grouped validation, and independent datasets.

## References

- Nakai, K. (1991). Yeast. UCI Machine Learning Repository. https://doi.org/10.24432/C5KG68
- Breiman, L. (2001). Random Forests. Machine Learning, 45, 5–32.
- Horton, P., & Nakai, K. (1997). Better prediction of protein cellular localization sites with the k nearest neighbors classifier.
- Pedregosa, F., et al. (2011). Scikit-learn: Machine Learning in Python. Journal of Machine Learning Research, 12, 2825–2830.
- Scikit-learn Documentation: https://scikit-learn.org/stable/

Additional references are available in the individual notebooks.

## Project Status

Completed — November 2026.

All classification experiments have been executed, documented, and integrated into the comparative evaluation.
