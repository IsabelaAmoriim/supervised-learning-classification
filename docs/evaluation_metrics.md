# Evaluation Metrics: Selection and Methodological Rationale

## 1. Evaluation Metric Selection

The selection of evaluation metrics depends on the characteristics of the dataset, the nature of the classification problem, the objectives of the application, and the consequences of classification errors.

The choice of a classification algorithm does not necessarily determine which evaluation metrics should be used. Different algorithms, such as K-Nearest Neighbors, Decision Trees, Random Forest, and Support Vector Machines, can be evaluated using the same metrics.

The fundamental question is: **What constitutes good performance for the problem under investigation?**

### 1.1. Factors Influencing Metric Selection

| Factor | Considerations |
|---|---|
| Classification type | Is the problem binary, multiclass, or multilabel? |
| Class distribution | Is the dataset balanced or imbalanced? |
| Error costs | Are certain classification errors more critical than others? |
| Application objectives | Is the goal to maximize overall accuracy or correctly identify specific classes? |
| Model output | Does the classifier provide class labels, decision scores, or probabilities? |
| Class importance | Should all classes contribute equally to the evaluation? |

These factors guide the selection of metrics that appropriately represent model performance.

---

## 2. Class Distribution

### 2.1. Balanced Datasets

When classes contain similar numbers of instances, accuracy can provide a representative measurement of overall classification performance, particularly when classification errors have comparable consequences.

Consider the following hypothetical dataset:

| Class | Number of instances | Proportion |
|---|---:|---:|
| A | 100 | 33.3% |
| B | 100 | 33.3% |
| C | 100 | 33.3% |
| **Total** | **300** | **100%** |

Since no class dominates the dataset, overall accuracy is less likely to be disproportionately influenced by a particular class.

Suitable evaluation metrics include:

- Accuracy
- Precision
- Recall
- F1-score

However, a balanced class distribution does not eliminate the need to investigate class-specific errors.

### 2.2. Imbalanced Datasets

When some classes contain substantially more instances than others, accuracy may conceal poor performance on minority classes.

Consider the following hypothetical dataset:

| Class | Number of instances | Proportion |
|---|---:|---:|
| A | 900 | 90% |
| B | 80 | 8% |
| C | 20 | 2% |
| **Total** | **1,000** | **100%** |

Suppose a classifier predicts every instance as belonging to Class A.

The resulting confusion matrix would be:

| Actual / Predicted | A | B | C |
|---|---:|---:|---:|
| A | 900 | 0 | 0 |
| B | 80 | 0 | 0 |
| C | 20 | 0 | 0 |

The classifier would achieve the following results:

| Metric | Result |
|---|---:|
| Accuracy | 90% |
| Recall — Class A | 100% |
| Recall — Class B | 0% |
| Recall — Class C | 0% |
| Macro Recall | 33.3% |

Despite achieving 90% accuracy, the classifier completely fails to recognize two of the three classes.

This example demonstrates why accuracy alone may be misleading when evaluating imbalanced datasets.

Suitable complementary metrics include:

- Macro F1-score
- Macro Recall
- Balanced Accuracy
- Class-specific evaluation metrics

This scenario is particularly relevant to the Yeast dataset.

---

## 3. Consequences of Classification Errors

The importance of different classification errors depends on the application. In some contexts, false positives and false negatives have substantially different consequences.

### 3.1. False Negatives

Consider a machine learning model designed to detect cancer.

A false negative occurs when a patient has cancer but the classifier incorrectly predicts that the patient does not have the disease.

In this scenario, failing to identify a positive instance may have serious consequences.

**Recall**, also known as sensitivity, is an appropriate metric when identifying as many actual positive instances as possible is a priority.

$$
Recall = \frac{TP}{TP + FN}
$$

Where:

- TP: True Positives
- FN: False Negatives

A higher number of false negatives reduces recall.

### 3.2. False Positives

Consider a spam detection system.

A false positive occurs when a legitimate email is incorrectly classified as spam. This may cause users to miss important messages.

When the reliability of positive predictions is a priority, **precision** becomes particularly relevant.

$$
Precision = \frac{TP}{TP + FP}
$$

Where:

- TP: True Positives
- FP: False Positives

For a fixed number of true positives, an increase in false positives reduces precision.

### 3.3. Balancing Precision and Recall

When both precision and recall are important, the F1-score provides a combined measurement through their harmonic mean.

$$
F1 = 2 \times \frac{Precision \times Recall}{Precision + Recall}
$$

The harmonic mean penalizes configurations in which one metric is substantially lower than the other.

Consider a hypothetical binary classification dataset containing 100 positive and 100 negative instances.

| Scenario | TP | TN | FP | FN |
|---|---:|---:|---:|---:|
| Classifier A | 80 | 80 | 20 | 20 |
| Classifier B | 100 | 60 | 40 | 0 |
| Classifier C | 60 | 100 | 0 | 40 |

The corresponding evaluation results are:

| Metric | Classifier A | Classifier B | Classifier C |
|---|---:|---:|---:|
| Accuracy | 80% | 80% | 80% |
| Precision | 80% | 71.4% | 100% |
| Recall | 80% | 100% | 60% |
| F1-score | 80% | 83.3% | 75% |

Although all three classifiers achieve the same accuracy, their error patterns are considerably different.

Classifier B prioritizes the identification of positive instances, while Classifier C produces more reliable positive predictions at the expense of missing actual positive instances.

The preferred classifier therefore depends on the application objectives.

---

## 4. Evaluation in Multiclass Classification

Precision, recall, and F1-score are commonly defined with respect to a positive class.

However, the Yeast dataset contains ten localization categories rather than a single positive and negative class.

In multiclass classification, each class can be evaluated independently by treating it as the positive class and grouping the remaining classes as negative. This approach is commonly referred to as One-vs-Rest.

The resulting class-specific metrics can then be aggregated using different averaging strategies.

### 4.1. Macro Average

Macro averaging calculates a metric independently for each class and computes the unweighted arithmetic mean.

$$
F1_{macro} = \frac{1}{K}\sum_{i=1}^{K}F1_i
$$

Where:

- K: Number of classes
- F1_i: F1-score of class i

Every class contributes equally to the final result, regardless of its number of instances.

**Advantages:**

- Gives equal importance to minority and majority classes.
- Helps identify poor performance on underrepresented classes.
- Is particularly relevant for imbalanced multiclass classification.

**Limitations:**

- Performance estimates for extremely rare classes may be unstable.
- Does not account for differences in class prevalence or application-specific error costs.

### 4.2. Weighted Average

Weighted averaging calculates the metric independently for each class and computes a weighted mean based on the number of actual instances belonging to each class.

$$
F1_{weighted} =
\frac{\sum_{i=1}^{K}n_iF1_i}
{\sum_{i=1}^{K}n_i}
$$

Where:

- n_i: Number of instances belonging to class i
- F1_i: F1-score of class i

Majority classes have a greater influence on the final result.

**Advantages:**

- Reflects the original class distribution.
- Provides an aggregate measurement weighted by class frequency.

**Limitations:**

- Poor performance on minority classes may be concealed by strong performance on majority classes.

### 4.3. Micro Average

Micro averaging aggregates the true positives, false positives, and false negatives across all classes before calculating the metric.

$$
Precision_{micro} =
\frac{\sum_{i=1}^{K}TP_i}
{\sum_{i=1}^{K}TP_i+\sum_{i=1}^{K}FP_i}
$$

$$
Recall_{micro} =
\frac{\sum_{i=1}^{K}TP_i}
{\sum_{i=1}^{K}TP_i+\sum_{i=1}^{K}FN_i}
$$

In single-label multiclass classification, Micro F1-score is equivalent to accuracy when all classes are included.

Consequently, it provides limited additional information about minority-class performance in the Yeast classification problem.

### 4.4. Comparison of Averaging Strategies

Consider the following hypothetical class-specific results:

| Class | Number of instances | F1-score |
|---|---:|---:|
| A | 900 | 90% |
| B | 80 | 60% |
| C | 20 | 10% |

#### Macro F1-score

$$
F1_{macro} = \frac{0.90+0.60+0.10}{3}
$$

$$
F1_{macro} \approx 53.33\%
$$

#### Weighted F1-score

$$
F1_{weighted} =
\frac{900(0.90)+80(0.60)+20(0.10)}
{1000}
$$

$$
F1_{weighted} = 86\%
$$

| Averaging strategy | Result |
|---|---:|
| Macro F1-score | 53.33% |
| Weighted F1-score | 86% |

The Weighted F1-score remains high despite the poor performance observed for Class C.

In contrast, Macro F1-score makes this limitation more evident because every class contributes equally to the final result.

These values are illustrative class-specific scores rather than experimental results from the Yeast dataset.

---

## 5. General Guidelines for Metric Selection

The following table summarizes evaluation metrics that may be appropriate under different classification scenarios.

| Problem characteristic or objective | Recommended metrics |
|---|---|
| Balanced classes and comparable error costs | Accuracy |
| Imbalanced class distribution | Macro F1-score, Balanced Accuracy |
| Minimize false negatives | Recall |
| Improve the reliability of positive predictions | Precision |
| Correctly identify negative instances | Specificity |
| Balance precision and recall | F1-score |
| Assign equal importance to every class | Macro Average |
| Assign importance according to class frequency | Weighted Average |
| Evaluate discrimination across decision thresholds | ROC-AUC |
| Evaluate the detection of rare positive classes | PR-AUC, Average Precision |
| Evaluate the quality of predicted probabilities | Log Loss, Brier Score |
| Investigate class-specific error patterns | Confusion Matrix |

These recommendations are guidelines rather than strict rules. Multiple evaluation metrics may be appropriate for the same classification problem.

---

## 6. Application to the Yeast Dataset

### 6.1. Dataset Characteristics

The Yeast dataset presents the following characteristics:

| Characteristic | Description |
|---|---|
| Classification type | Single-label multiclass classification |
| Number of instances | 1,484 |
| Number of predictive features | 8 |
| Number of classes | 10 |
| Class distribution | Highly imbalanced |
| Majority class | CYT |
| Minority class | ERL |
| Imbalance ratio | Approximately 92.6:1 |

The expected class distribution is presented below.

| Class | Number of instances | Proportion |
|---|---:|---:|
| CYT | 463 | 31.20% |
| NUC | 429 | 28.91% |
| MIT | 244 | 16.44% |
| ME3 | 163 | 10.98% |
| ME2 | 51 | 3.44% |
| ME1 | 44 | 2.96% |
| EXC | 35 | 2.36% |
| VAC | 30 | 2.02% |
| POX | 20 | 1.35% |
| ERL | 5 | 0.34% |
| **Total** | **1,484** | **100%** |

The class distribution should be confirmed against the dataset version used in the experiments.

The imbalance ratio is calculated as:

$$
IR = \frac{N_{majority}}{N_{minority}}
$$

$$
IR = \frac{463}{5} = 92.6
$$

The majority class contains approximately 93 times as many instances as the minority class.

### 6.2. Evaluation Objectives

The following questions guide metric selection for this project:

| Methodological question | Answer |
|---|---|
| Is this a multiclass classification problem? | Yes. |
| Is the dataset balanced? | No. |
| Is there a single predefined positive class? | No. |
| Has a specific biological error cost been established? | No. |
| Should minority classes be recognized? | Yes. |
| Should all classes contribute equally to the primary evaluation metric? | Yes. |
| Should both precision and recall be considered? | Yes. |

The experimental objective is not exclusively to maximize the total number of correct predictions, but also to investigate whether classifiers can identify proteins belonging to less represented localization categories.

---

## 7. Selected Evaluation Metrics

### 7.1. Primary Metric: Macro F1-score

Macro F1-score is selected as the primary evaluation metric because the Yeast dataset presents substantial class imbalance.

Unlike accuracy and frequency-weighted metrics, Macro F1-score assigns equal importance to every class while considering both precision and recall.

This reduces the influence of majority classes on the aggregate evaluation and provides greater visibility into minority-class performance.

The choice also reflects the absence of an established application-specific cost that would justify prioritizing a particular localization category or type of classification error.

### 7.2. Complementary Metrics

| Metric | Evaluation objective |
|---|---|
| Accuracy | Measure the overall proportion of correct predictions. |
| Macro Precision | Evaluate the average reliability of predictions across classes. |
| Macro Recall | Evaluate the average ability to recognize instances from each class. |
| Class-specific metrics | Investigate performance for individual localization categories, particularly minority classes. |
| Confusion Matrix | Identify which protein localization categories are frequently confused. |

#### Accuracy

$$
Accuracy = \frac{\text{Number of correct predictions}}{\text{Total number of predictions}}
$$

#### Macro Precision

$$
Precision_{macro} =
\frac{1}{K}\sum_{i=1}^{K}Precision_i
$$

#### Macro Recall

$$
Recall_{macro} =
\frac{1}{K}\sum_{i=1}^{K}Recall_i
$$

#### Confusion Matrix

For a classification problem containing K classes, the confusion matrix has dimensions K × K.

For the Yeast dataset, this corresponds to a 10 × 10 matrix.

Rows represent actual classes, while columns represent predicted classes.

Diagonal elements represent correct predictions, whereas off-diagonal elements represent classification errors.

The confusion matrix will support the interpretation of class-specific performance and complement aggregate evaluation metrics.

---

## 8. Alternatives Considered

The following metrics were considered as alternatives to Macro F1-score as the primary evaluation metric.

| Metric | Reason for not selecting it as the primary metric |
|---|---|
| Accuracy | May conceal poor performance on minority classes. |
| Macro Precision | Does not directly account for actual instances that were not correctly identified. |
| Macro Recall | Does not directly penalize false positive predictions for each class. |
| Weighted F1-score | Assigns greater importance to more frequent classes. |
| Micro F1-score | Equivalent to accuracy in this single-label multiclass problem. |
| ROC-AUC | Requires a multiclass aggregation strategy and model scores; evaluates discrimination rather than the quality of final class predictions directly. |
| Balanced Accuracy | Equivalent to Macro Recall in standard multiclass classification; does not explicitly balance precision and recall. |
| PR-AUC | Requires class-specific prediction scores and an appropriate multiclass aggregation strategy. |

These metrics are not inherently unsuitable. Their relevance depends on the research objectives and the information required from the evaluation.

---

## 9. Limitations

Although Macro F1-score is appropriate for the objectives of this project, it has important limitations.

The ERL class contains only five instances. Consequently, class-specific performance estimates may be highly sensitive to individual classification errors.

Under Stratified 5-Fold Cross-Validation, each validation fold is expected to contain only one ERL instance, assuming the original class distribution is preserved.

Therefore, stratification does not eliminate uncertainty associated with extremely rare classes.

To provide a more comprehensive evaluation, aggregate metrics should be interpreted alongside:

- Class-specific precision, recall, and F1-score.
- Confusion matrices.
- Mean performance across validation folds.
- Standard deviation across validation folds.
- The number of instances supporting each class-specific result.

The final model recommendation should consider the experimental evidence rather than relying exclusively on a single aggregate metric.

---

## 10. Summary of Methodological Decisions

| Decision | Selected approach |
|---|---|
| Primary evaluation metric | Macro F1-score |
| Complementary metrics | Accuracy, Macro Precision, Macro Recall |
| Class-specific evaluation | Precision, Recall, F1-score, Support |
| Error analysis | Confusion Matrix |
| Class aggregation | Macro Average |
| Evaluation protocol | Stratified 5-Fold Cross-Validation |
| Main justification | Severe multiclass imbalance |
| Main limitation | Unstable performance estimates for extremely rare classes |

The selected evaluation framework aims to provide a comprehensive and consistent comparison of supervised classification algorithms applied to protein subcellular localization prediction.

All classifiers will be evaluated using the same metrics and experimental partitions.

## Status

Proposed evaluation methodology, subject to verification through experimental results.

## References

- UCI Machine Learning Repository. Yeast Dataset. https://archive.ics.uci.edu/dataset/110/yeast
- Scikit-learn. Classification Metrics. https://scikit-learn.org/stable/modules/model_evaluation.html
- Scikit-learn. F1-score. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.f1_score.html
- Scikit-learn. Balanced Accuracy. https://scikit-learn.org/stable/modules/generated/sklearn.metrics.balanced_accuracy_score.html
