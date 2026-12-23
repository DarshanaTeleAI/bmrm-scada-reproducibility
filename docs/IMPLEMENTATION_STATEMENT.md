# Implementation details for the manuscript

The following text is grounded in the saved console output of the uploaded Tables 13–14 notebook. Confirm that this recorded run is the one represented by the final manuscript rows before inserting it.

## Proposed manuscript paragraph

The recorded generator-comparison run used Python 3.14.6, scikit-learn 1.8.0, CTGAN 0.12.1, imbalanced-learn 0.14.2, and PyTorch 2.14.1+cpu, with CUDA unavailable. BMRM reconstruction uses scikit-learn RandomForestRegressor with MultiOutputRegressor, while the IDS comparisons use scikit-learn classifiers. CTGAN uses the standalone CTGAN package, and the main SMOTE comparison uses imbalanced-learn. The numerical TabDDPM baseline uses the upstream implementation recorded at commit b476257dd460b778ba09eb97f7a51d6490fa17f8. Method-specific settings, seeds, evaluation procedures, and source provenance are documented with the curated notebooks.

## Response wording after the files have been reviewed

We thank the reviewer for this suggestion. We have consolidated the available implementation details by method and recovered software versions from the saved execution output. These distinguish the standalone CTGAN implementation, imbalanced-learn SMOTE, the numerical TabDDPM baseline, and the scikit-learn reconstruction and IDS models. The supporting code identifies the corresponding configurations, seeds, required inputs, and execution sequence. Exact versions are reported where they are supported by the original run records.

Before using “we have,” apply the implementation paragraph to the manuscript. Add a repository URL only after actual publication. The code package has not been independently run to regenerate the experimental results, and the missing SDV/physical-check/sensitivity-grid programs and historical environment records remain listed in PROVENANCE.md.
