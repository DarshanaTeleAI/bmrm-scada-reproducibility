# Software evidence

These versions come from saved execution output in the submitted generator-comparison notebook, not from the packaging environment.

| Component | Observed value | Evidence and scope |
| --- | --- | --- |
| Python | 3.14.6 | Saved output in Tables 13–14 notebook and the selected Tables 11–12 notebook |
| scikit-learn | 1.8.0 | Saved baseline-comparison output; ablation code also checks this version |
| CTGAN | 0.12.1 | Saved baseline-comparison output |
| imbalanced-learn | 0.14.2 | Saved baseline-comparison output; fallback install text instead requests 0.14.1 |
| PyTorch | 2.14.1+cpu | Saved baseline-comparison output; CUDA availability False; fallback install text instead requests 2.10.0 |
| NumPy, pandas, SciPy, joblib, threadpoolctl, psutil, plotting packages | Not established from saved console outputs | Imports identify use. Original environment manifests are needed for exact historical pins |
| TabDDPM | Upstream commit b476257dd460b778ba09eb97f7a51d6490fa17f8 | Commit and file digests embedded in the selected generator-comparison source |
| TensorFlow/Keras | Historical reference imports only, version unknown | No inference that TensorFlow generated the main BMRM results |
| SDV quality-report implementation | Not supplied | The uploaded notebooks do not establish the implementation or version used for the manuscript SDV report |

Notebook `language_info` metadata is retained but is not treated as proof that every cell ran in the same environment. Source-file fallback installation hints are not substituted for saved runtime output.

The resource-measurement manuscript reports Windows 11, Intel Core Ultra 9 288V, approximately 31.57 GiB RAM, 100-tree RF and two fitting jobs. Hardware-dependent timing is not expected to be identical on another machine.

Use `python scripts/capture_environment.py` to record a new environment without fitting any models. Archive the JSON beside the results of each run. This captures the new runtime only and does not recover historical versions.
