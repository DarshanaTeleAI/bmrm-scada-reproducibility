# Local input files

Datasets are excluded. Place the following files here without resaving or altering their byte representation when a workflow checks fingerprints.

| Input | Used by |
| --- | --- |
| Power_allMinMaxFinal-train.csv | Training, all principal IDS comparisons |
| Power_allMinMaxFinal-test.csv | Principal real-test evaluations |
| Power_allMinMaxFinal.csv | Table 11 full-real CV benchmark |
| normal_real_attack_mix-train.csv | Tables 12–14 attack augmentation |
| normal_mix_attack_real-train.csv | Table 12 normal augmentation and ablation template |
| normal_mix_attack_real_bal-train.csv | Tables 12–14 and resampling balanced BMRM scenario |
| TR4MinMaxPRSynNormal.csv | Saved-normal duplication diagnostics |
| TR4MinMaxPRSynAttack.csv | Saved-attack duplication diagnostics |
| Power_allMinMax.csv | Historical reference and optional source-membership checks |

Additional assessment code expects `Synthetic Datasets/SynNormal_data.csv`, `SynAttack_data.csv`, `synthetic_normal_CTGAN.csv`, `synthetic_attack_CTGAN.csv`, `synthetic_normal_Diffusion.csv`, `synthetic_attack_Diffusion.csv`, `synthetic_normal_SMOTE.csv`, and `synthetic_attack_SMOTE.csv` relative to this data folder. Those synthetic files may belong to separate earlier runs; do not assume equivalence to newly generated outputs.

The real split has 116 numerical measurement columns plus `Label`, with normal 0 and attack 1. Train has 57,658 records (16,402 normal, 41,256 attack); test has 14,415 (4,226 normal, 10,189 attack). Preserve the feature names, order, labels, row order and CSV precision. Some IDS workflows deliberately use a 96-feature subset excluding the five frequency/impedance/status fields per PMU; do not silently change it to 116.

Obtain the public raw MSU/ORNL power-system data and the authors' exact prepared-file release separately. An authoritative download URL and redistribution terms for the exact processed release were not supplied. This package does not invent a dataset link or reconstruct missing prepared files from filenames.
