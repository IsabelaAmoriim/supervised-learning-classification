# Research Problem and Biological Background

## 1. Biological Background

Yeasts are unicellular eukaryotic organisms belonging to the fungal kingdom. Their cells contain specialized compartments, including the nucleus, mitochondria, vacuoles, and endoplasmic reticulum.

Proteins perform different biological functions, and their subcellular localization plays an important role in determining their functional activity. Specific characteristics of amino acid sequences can provide information about protein localization.

## 2. Problem Definition

This project investigates protein subcellular localization prediction using supervised machine learning.

The Yeast dataset, available through the UCI Machine Learning Repository, contains 1,484 instances and eight predictive features derived from protein sequence characteristics.

The objective is to predict the localization category of a protein based on these numerical features. Since the target variable consists of ten possible categories, this is a multiclass classification problem.

## 3. Research Motivation

Predicting protein localization is a relevant problem in bioinformatics because localization provides information about protein function and cellular processes.

From a machine learning perspective, this dataset also provides an opportunity to investigate challenges associated with imbalanced multiclass classification, model generalization, and performance evaluation.

## 4. Research Objectives

- Investigate the characteristics and limitations of the Yeast dataset.
- Compare different supervised classification algorithms.
- Evaluate the impact of data preprocessing and hyperparameter configurations.
- Investigate the effects of class imbalance on model performance.
- Identify an appropriate classification model based on experimental evidence.
- Ensure experimental reproducibility and justify methodological decisions.

## 5. Scope and Limitations

This project uses previously extracted protein features rather than raw amino acid sequences.

The experiments aim to evaluate classification performance on the available dataset. The results should not be interpreted as experimental biological validation or generalized to other organisms without further investigation.

## References

- Nakai, K. (1991). Yeast [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5KG68
- Nakai, K., & Kanehisa, M. (1992). A knowledge base for predicting protein localization sites in eukaryotic cells. Genomics, 14, 897–911.
