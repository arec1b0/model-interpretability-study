"""
Setup verification script for Model Interpretability Study
Run this after installing requirements to verify the environment.
Includes checks for advanced extensions.
"""

import sys
from pathlib import Path

def verify_imports():
    """Verify all required packages can be imported."""
    required_packages = [
        ('numpy', 'NumPy'),
        ('pandas', 'Pandas'),
        ('sklearn', 'scikit-learn'),
        ('matplotlib', 'Matplotlib'),
        ('seaborn', 'Seaborn'),
        ('shap', 'SHAP'),
        ('lime', 'LIME'),
        ('jupyter', 'Jupyter'),
    ]
    
    print("Verifying package imports...")
    all_ok = True
    
    for package, name in required_packages:
        try:
            __import__(package)
            print(f"✓ {name}")
        except ImportError:
            print(f"✗ {name} - NOT FOUND")
            all_ok = False
    
    return all_ok

def verify_directories():
    """Verify project directory structure."""
    print("\nVerifying directory structure...")
    
    required_dirs = [
        'notebooks',
        'data',
        'outputs/figures',
        'outputs/results'
    ]
    
    all_ok = True
    for dir_path in required_dirs:
        path = Path(dir_path)
        if path.exists():
            print(f"✓ {dir_path}/")
        else:
            print(f"✗ {dir_path}/ - NOT FOUND")
            all_ok = False
    
    return all_ok

def verify_files():
    """Verify core project files exist."""
    print("\nVerifying project files...")
    
    required_files = [
        'README.md',
        'requirements.txt',
        'notebooks/interpretability_guide.ipynb',
        'notebooks/advanced_extensions.ipynb',
        'RESULTS_ANALYSIS.md',
        'TROUBLESHOOTING.md',
        'EXTENSIONS_GUIDE.md'
    ]
    
    all_ok = True
    for file_path in required_files:
        path = Path(file_path)
        if path.exists():
            print(f"✓ {file_path}")
        else:
            print(f"✗ {file_path} - NOT FOUND")
            all_ok = False
    
    return all_ok

def check_outputs():
    """Check if notebooks have been run (optional check)."""
    print("\nChecking for generated outputs (optional)...")
    
    expected_figures = [
        '01_feature_distributions.png',
        '02_model_performance.png',
        '03_shap_global_importance.png',
        '13_sample_types_analysis.png',  # Extensions
        '14_ice_plots.png',
        '15_shap_confidence_intervals.png',
        '16_rf_vs_gbr_comparison.png'
    ]
    
    figures_path = Path('outputs/figures')
    found_count = 0
    
    for fig in expected_figures:
        if (figures_path / fig).exists():
            found_count += 1
    
    if found_count > 0:
        print(f"✓ Found {found_count}/{len(expected_figures)} expected figures")
        if found_count == len(expected_figures):
            print("  All outputs generated!")
    else:
        print("ℹ No outputs found (run notebooks to generate)")
    
    return True  # Optional check, doesn't fail

def main():
    """Run all verification checks."""
    print("=" * 60)
    print("Model Interpretability Study - Setup Verification")
    print("=" * 60)
    
    imports_ok = verify_imports()
    dirs_ok = verify_directories()
    files_ok = verify_files()
    check_outputs()  # Optional check
    
    print("\n" + "=" * 60)
    if imports_ok and dirs_ok and files_ok:
        print("✓ All checks passed! Setup is complete.")
        print("\nNext steps:")
        print("1. Run: jupyter notebook notebooks/interpretability_guide.ipynb")
        print("2. Execute all cells sequentially")
        print("3. Run: jupyter notebook notebooks/advanced_extensions.ipynb")
        print("4. Review outputs in outputs/figures/ and outputs/results/")
        print("\nDocumentation:")
        print("- README.md - Quick start guide")
        print("- RESULTS_ANALYSIS.md - Main findings")
        print("- EXTENSIONS_GUIDE.md - Advanced techniques")
        print("- TROUBLESHOOTING.md - Common issues")
        return 0
    else:
        print("✗ Some checks failed. Please review errors above.")
        if not imports_ok:
            print("\nTo install missing packages:")
            print("  pip install -r requirements.txt")
        return 1

if __name__ == '__main__':
    sys.exit(main())