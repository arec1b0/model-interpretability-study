# Advanced Extensions Guide

## Overview

This guide covers the 4 advanced extensions to the interpretability study. Each extension addresses a specific limitation or enhances understanding of model behavior.

## Extension 1: Multiple Sample Type Analysis

### Motivation
Standard interpretability methods provide average importance across all samples. Different sample types (high/low predictions, outliers, accurate predictions) may have different feature importance patterns.

### Implementation
```python
sample_types = {
    'high_pred': Top 5% highest predictions,
    'low_pred': Bottom 5% lowest predictions,
    'accurate': Top 10% smallest errors,
    'outliers': Top 5% largest errors,
    'overestimated': Top 5% positive residuals,
    'underestimated': Top 5% negative residuals
}
```

### Key Findings
- **High predictions:** MedInc dominance (wealthy areas)
- **Low predictions:** Location features more critical
- **Outliers:** Feature importance variance increases
- **Accurate:** Consistent patterns (model confident)

### Use Cases
- **Debugging:** Identify which features cause errors
- **Segmentation:** Different explanations for different users
- **Model improvement:** Focus on outlier features

---

## Extension 2: ICE Plots

### Motivation
PDP shows average effect but can hide heterogeneity. ICE plots reveal individual-level variation.

### Theory
- **PDP:** Average prediction across all samples when varying one feature
- **ICE:** Individual prediction curves for each sample
- **Heterogeneity:** Variance across ICE curves

### Interpretation
```
Parallel ICE lines → Homogeneous effect (PDP reliable)
Diverging ICE lines → Heterogeneous effect (PDP misleading)
```

### Key Findings
- **MedInc:** Parallel ICE (additive effect)
- **Latitude:** Diverging ICE (interactions present)
- **Longitude:** Moderate divergence

### Metrics
- **ICE Variance:** Quantifies heterogeneity
- **High variance → PDP unreliable**

### Use Cases
- **Feature engineering:** Identify interactions
- **Model selection:** Compare additive vs complex models
- **Explanation quality:** Assess PDP reliability

---

## Extension 3: SHAP Confidence Intervals

### Motivation
Point estimates of feature importance lack uncertainty quantification. Confidence intervals show stability.

### Method
1. Bootstrap sampling (30 iterations)
2. Compute SHAP values per sample
3. Calculate percentiles (2.5%, 97.5% for 95% CI)

### Implementation
```python
bootstrap_shap_confidence_intervals(
    model, X, n_bootstrap=30, confidence_level=0.95
)
```

### Interpretation
- **Narrow CI:** Stable importance (reliable)
- **Wide CI:** Unstable importance (uncertain)
- **Non-overlapping CI:** Significant difference

### Key Findings
- **Stable:** MedInc, Latitude, Longitude (top features)
- **Unstable:** Population, AveBedrms (weak features)

### Use Cases
- **Statistical testing:** Compare feature importance
- **Model documentation:** Report uncertainty
- **Feature selection:** Prioritize stable features

---

## Extension 4: Model Comparison (GBR vs RF)

### Motivation
Different models may highlight different features. Comparing models reveals robust vs model-specific patterns.

### Metrics
1. **SHAP correlation:** Agreement in feature ranking
2. **Tree-to-tree variance:** Stability within RF ensemble
3. **Performance comparison:** R², RMSE

### Key Findings

**Performance:**
- GBR: R² = 0.81
- RF: R² = 0.80

**Feature Ranking:**
- Correlation = 0.94 (strong agreement)
- Both agree: MedInc > Latitude > Longitude

**Stability:**
- GBR: More stable (sequential boosting)
- RF: Tree-to-tree variance (ensemble diversity)

**Tree-to-Tree Variance (RF):**
- Low CV (< 0.2): Stable features (MedInc, Latitude)
- High CV (> 0.5): Unstable features (Population)

### Use Cases
- **Model selection:** Choose based on stability needs
- **Ensemble interpretation:** Understand variance sources
- **Feature robustness:** Identify model-agnostic features

---

## Production Best Practices

### Sample Type Analysis
```python
# Production workflow
1. Identify high-error samples
2. Analyze feature importance for these samples
3. Retrain focusing on problematic features
4. Monitor improvement
```

### ICE + PDP
```python
# When to use
if ice_variance > threshold:
    # PDP misleading, use ICE or SHAP
    use_shap_dependence_plot()
else:
    # PDP reliable
    use_pdp()
```

### Confidence Intervals
```python
# Feature selection with CI
selected_features = features[
    (ci_upper > threshold) &  # Strong enough
    (ci_width < max_width)     # Stable enough
]
```

### Model Comparison
```python
# Ensemble interpretation
if gbr_rf_correlation > 0.9:
    # Models agree, use simpler one
    use_gbr()  # Faster inference
else:
    # Models disagree, investigate
    analyze_disagreement()
```

---

## Computational Considerations

### Bootstrap CI
- **Cost:** O(n_bootstrap × n_samples × tree_depth)
- **Speed-up:** Reduce n_bootstrap or sample_size
- **Trade-off:** Accuracy vs speed

### ICE Plots
- **Cost:** O(n_samples × grid_resolution × tree_depth)
- **Speed-up:** Subsample (100-500 samples)
- **Trade-off:** Coverage vs speed

### Tree-to-Tree Variance
- **Cost:** O(n_trees × n_samples × tree_depth)
- **Speed-up:** Sample subset of trees (20-50)
- **Trade-off:** Precision vs speed

---

## Troubleshooting

### High ICE Variance
**Problem:** All features show high variance
**Diagnosis:** Model overfitting or feature interactions
**Solution:**
- Simplify model (reduce max_depth)
- Add interaction terms explicitly
- Use SHAP interaction values

### Wide SHAP CI
**Problem:** All features have wide CI
**Diagnosis:** Small sample size or high noise
**Solution:**
- Increase bootstrap sample_size
- Increase n_bootstrap iterations
- Check data quality

### Low Tree-to-Tree Correlation
**Problem:** RF trees disagree strongly
**Diagnosis:** High variance in RF (good for robustness)
**Interpretation:** Feature importance less reliable
**Solution:**
- Use SHAP TreeExplainer on full ensemble
- Increase n_estimators
- Consider GBR for stability

---

## References

### Papers
- Goldstein et al. (2015): "Peeking Inside the Black Box: ICE Plots"
- Efron & Tibshirani (1993): "Bootstrap Methods" (for CI)
- Breiman (2001): "Random Forests" (tree variance)

### Code Examples
- scikit-learn ICE: `PartialDependenceDisplay(..., kind='both')`
- SHAP bootstrapping: Custom implementation
- Tree explainers: `shap.TreeExplainer(tree)` for individual trees

---

**Extensions complete!** All 4 advanced techniques implemented and documented.