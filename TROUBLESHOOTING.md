# Troubleshooting Guide

## Common Issues & Solutions

### 1. SHAP Waterfall Plot Error

**Error:**
```
ValueError: setting an array element with a sequence
```

**Solution:**
```python
# ❌ Wrong
explanation = shap.Explanation(
    values=shap_values[idx],
    data=X_test.iloc[idx]  # Pandas Series
)

# ✅ Correct
explanation = shap.Explanation(
    values=shap_values[idx],
    data=X_test.iloc[idx].values  # NumPy array
)
```

### 2. LIME Stability Issues

**Problem:** High variance across seeds (CV > 0.5)

**Diagnosis:**
- Feature has weak effect
- Local neighborhood too sparse
- Linear approximation poor fit

**Solutions:**
```python
# Increase neighborhood size
explainer = lime_tabular.LimeTabularExplainer(
    ...,
    kernel_width=3.0  # Default is None (automatic)
)

# Increase samples
explanation = explainer.explain_instance(
    ...,
    num_samples=10000  # Default 5000
)
```

### 3. Permutation Importance Near-Zero

**Problem:** All features show ~0 importance

**Causes:**
- Model overfit (test set different distribution)
- Features highly correlated (permuting one has no effect)
- Scoring metric inappropriate

**Debug:**
```python
# Check baseline score
baseline_score = -mean_squared_error(y_test, model.predict(X_test))
print(f"Baseline: {baseline_score}")

# Check per-feature manually
from sklearn.utils import shuffle
X_test_perm = X_test.copy()
X_test_perm['MedInc'] = shuffle(X_test_perm['MedInc'], random_state=42)
perm_score = -mean_squared_error(y_test, model.predict(X_test_perm))
print(f"After permuting MedInc: {perm_score}")
print(f"Importance: {baseline_score - perm_score}")
```

### 4. PDP Extrapolation Warnings

**Warning:**
```
Warning: Some samples outside training distribution
```

**Solution:**
```python
# Limit grid to training range
from sklearn.inspection import PartialDependenceDisplay

# Get feature ranges
feature_ranges = {
    col: (X_train[col].min(), X_train[col].max())
    for col in X_train.columns
}

# Use in PDP
display = PartialDependenceDisplay.from_estimator(
    model, X_test,
    features=['MedInc'],
    grid_resolution=50,
    feature_names=feature_names
)
```

### 5. Memory Issues with Large Datasets

**Problem:** Kernel crashes with large X_test

**Solutions:**

**SHAP:**
```python
# Sample subset
n_explain = 1000
X_test_sample = X_test.sample(n=n_explain, random_state=42)
shap_values = explainer.shap_values(X_test_sample)
```

**LIME:**
```python
# LIME already works on single samples
# No changes needed
```

**Permutation:**
```python
# Use smaller n_repeats
perm_importance = permutation_importance(
    model, X_test, y_test,
    n_repeats=5,  # Instead of 10
    random_state=42
)
```

### 6. Dependency Version Conflicts

**Error:**
```
ImportError: cannot import name 'X' from 'Y'
```

**Solution:**
```bash
# Create fresh environment
conda create -n interp python=3.9
conda activate interp

# Install from requirements.txt
pip install -r requirements.txt

# Verify versions
pip list | grep -E "(shap|lime|scikit-learn)"
```

### 7. Matplotlib Display Issues

**Problem:** Plots not showing in Jupyter

**Solutions:**
```python
# Add magic command
%matplotlib inline

# Or use explicit show
import matplotlib.pyplot as plt
plt.show()

# For high-DPI displays
%config InlineBackend.figure_format = 'retina'
```

## Performance Optimization

### SHAP Speed-Up
```python
# Use TreeExplainer for trees (100x faster than KernelExplainer)
explainer = shap.TreeExplainer(model)  # ✅ Fast

# Avoid KernelExplainer for trees
explainer = shap.KernelExplainer(model.predict, X_train)  # ❌ Slow
```

### LIME Parallelization
```python
# Use multiple cores (not in notebook by default)
from joblib import Parallel, delayed

def explain_sample(idx):
    return explainer.explain_instance(
        X_test.iloc[idx].values,
        model.predict
    )

explanations = Parallel(n_jobs=4)(
    delayed(explain_sample)(i) for i in range(100)
)
```

### Permutation Caching
```python
# Cache results for reuse
import joblib

# Save
joblib.dump(perm_importance, 'perm_importance.pkl')

# Load
perm_importance = joblib.load('perm_importance.pkl')
```

---

**For additional help:** Open an issue or refer to official documentation
