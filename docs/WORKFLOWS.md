# Running the selected workflows

Every notebook begins with a repository-root resolver. Launch Jupyter inside the repository and run cells in order. Configure `DATA_DIR` if inputs are outside `data/`. Keep the historical filenames and exact CSV bytes for workflows that verify hashes. Workflows can write generated CSVs and caches locally, and `.gitignore` excludes data and results from commits.

## Training-only BMRM reconstruction

`bmrm_training_and_resource_profiling.ipynb` needs only `Power_allMinMaxFinal-train.csv`. It uses fixed 70/46 feature lists and class-specific MOR/RMOR forests, then predicts both blocks from paired source rows. It does not rerun pairwise dependency selection. It reserves the test filename without reading it. The last provenance-export block was accidentally Markdown in the supplied notebook; it is restored to code in this package. Its saved execution output ends during normal-class fitting, so a completed historical profiling run is not established by this notebook output alone.

## Tables 11 and 12

`ids_baseline_and_bmrm_augmentation.ipynb` needs the full-real normalized file, the train/test split, and all three prepared BMRM scenario files. Uses the selected single seed 42, stratified 10-fold evaluation, probability AUC, fold selection, resource workers, input fingerprints and metric checks. Uses embedded workers rather than a missing local package. This notebook reads full-real data for the Table 11 CV benchmark; this differs from the Table 12 training-only input.

## Tables 13 and 14

`generator_comparison_and_ids_resources.ipynb` needs the real train/test files plus attack-mixture and balanced-normal prepared BMRM files. It fits CTGAN, TabDDPM numerical diffusion and imbalanced-learn SMOTE on training data and assembles matching scenarios. It reuses saved BMRM data rather than fitting BMRM. The configuration includes CTGAN 300 epochs, dimensions 256/256; TabDDPM 1,000 updates, 1,000 steps, cosine schedule and batch size 4,096; SMOTE five neighbors. Original input hashes and template-membership checks are retained. Baseline fitting can be expensive. Automatic dependency installation is disabled; use the requirements files and restart the kernel first.

## Table 16

`reconstruction_and_partition_ablation.ipynb` uses the real train/test files and the unbalanced `normal_mix_attack_real-train.csv` template. It runs the MOR-only, RMOR-only and random-partition variants and preserves the saved balanced full-BMRM row as a reference. The source explicitly distinguishes template size and source conditions; it is a configuration comparison. Do not relabel it as a size-matched component-isolation experiment. The earlier alternative ablation notebook is excluded because it uses another source/template and contains a forced rerun cell.

## Table 17 and duplication diagnostics

`duplication_nearest_neighbors_and_resampling.ipynb` needs the split files, saved balanced BMRM dataset, and original normal/attack synthetic files. The original generation-source file is optional for provenance checks; if supplied, the notebook compares source membership. All three seeds are retained. Full saved BMRM data are reused. Before making training-only provenance claims about those saved samples, resolve the source distinction described in PROVENANCE.md.

## Additional quality and similarity workflows

`synthetic_fidelity_and_ids_assessment.ipynb` expects class-wise synthetic files under `data/Synthetic Datasets/`, plus the real train/test split. It includes feature-wise distributional tests, normalized distances, and additional classifier diagnostics. Its output-to-manuscript correspondence is unconfirmed, so it should be described as supplementary code until the author identifies the matching run. The schema must match exactly; some generators create different row counts and this notebook performs its own matching.

`saved_generator_similarity.ipynb` reads existing CTGAN, diffusion, and SMOTE normal/attack files under that same synthetic folder and uses the real test file as the origin-discriminator reference. It does not synthesize data or establish unseen IDS generalization. The supplied notebook has no saved run output.

## Historical and optional reference code

`original_dependency_and_reconstruction.ipynb` preserves generation-stage cells from the original EDA copy. It reads `data/Power_allMinMax.csv`, learns dependencies, then overrides the selected partition with hard-coded feature lists. The displayed class-switch line is commented out in the source despite an attack-oriented output filename. Review the class selector and output filename before running. This is historical method code, not a verified training-only source of the published synthetic files. Unused TensorFlow imports remain in that reference; its runtime is separate from the core requirements.

`feature_group_similarity_diagnostics.ipynb` evaluates individual features and groups against training data. It is optional and differs from the manuscript origin-discriminator protocol. `numerical_ddpm_baseline_prototype.ipynb` contains an early custom numerical DDPM with 50 epochs and different settings. It is not the upstream TabDDPM code used for Tables 13–14.
