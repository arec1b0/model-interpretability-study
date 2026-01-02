# Model Interpretability Deep Dive

A systematic study comparing SHAP, LIME, Permutation Importance, and Partial Dependence Plots (PDP) on a single dataset with consistent evaluation criteria.

## Overview

This project provides a comprehensive, notebook-based guide to model interpretability methods. All methods are applied to the same trained model and evaluation set, enabling fair comparison.

## Setup

### Prerequisites
- Python 3.8+
- Jupyter Notebook or JupyterLab
- Windows 11 (target environment)

### Installation
```bash
pip install -r requirements.txt
```

## Quick Start

1. Open `notebooks/interpretability_guide.ipynb` in Jupyter
2. Run cells sequentially from top to bottom
3. All outputs (figures, results) are generated in `outputs/` directory

## Project Structure

- `notebooks/` — Main interpretability guide notebook
- `data/` — Dataset storage (auto-populated)
- `outputs/figures/` — Generated visualizations
- `outputs/results/` — Comparison tables and findings

## Methods Covered

1. **SHAP** — Global and local feature importance via Shapley values
2. **LIME** — Local interpretable model-agnostic explanations
3. **Permutation Importance** — Model-agnostic feature importance via permutation
4. **PDP** — Partial Dependence Plots for feature effects

## Comparison Framework

Each method is evaluated on:
- Global vs Local scope
- Model fidelity
- Stability/variance
- Computational cost
- Correlation artifacts
- Actionability

## Reproducibility

All random seeds are fixed. The notebook is deterministic and runnable top-to-bottom.

## Advanced Extensions

The project includes advanced interpretability analysis in `notebooks/advanced_extensions.ipynb`:

### Extension 1: Sample Type Analysis
- Analyzes SHAP importance across different prediction types (high/low/outliers/accurate)
- Identifies when features matter most
- Output: `13_sample_types_analysis.png`, `sample_types_summary.csv`

### Extension 2: ICE Plots
- Individual Conditional Expectation plots reveal heterogeneity
- Quantifies when PDP is misleading
- Shows feature interactions at individual level
- Output: `14_ice_plots.png`

### Extension 3: SHAP Confidence Intervals
- Bootstrap-based uncertainty quantification
- 95% confidence intervals for feature importance
- Identifies stable vs unstable features
- Output: `15_shap_confidence_intervals.png`

### Extension 4: Model Comparison
- Random Forest vs Gradient Boosting analysis
- Tree-to-tree variance in RF
- Feature importance correlation across models
- Output: `16_rf_vs_gbr_comparison.png`, `model_comparison.csv`

### Running Extensions
```bash
# After running main notebook
jupyter notebook notebooks/advanced_extensions.ipynb
```

**Expected additional outputs:**
- 4 new figures (13-16)
- 2 new CSV files
- ~15 minutes runtime

## Complete Workflow

1. **Setup:** `pip install -r requirements.txt`
2. **Verify:** `python verify_setup.py`
3. **Main Analysis:** Run `interpretability_guide.ipynb`
4. **Extensions:** Run `advanced_extensions.ipynb`
5. **Results:** Check `outputs/` directory

## Output Summary

### Figures Generated
- 01-02: Data exploration and model performance
- 03-05: SHAP analysis (global, beeswarm, local)
- 06-07: LIME analysis (local, stability)
- 08: Permutation importance
- 09-10: PDP (1D, 2D)
- 11-12: Method comparison and disagreement
- 13: Sample type analysis
- 14: ICE plots
- 15: SHAP confidence intervals
- 16: Model comparison (GBR vs RF)

### Data Files
- `method_comparison.csv`: Comparison framework results
- `study_summary.csv`: Overall study metrics
- `sample_types_summary.csv`: SHAP by sample type
- `model_comparison.csv`: GBR vs RF metrics