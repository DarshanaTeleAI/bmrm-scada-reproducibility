# Provenance and remaining author confirmations

## Selection basis

Selection uses saved console outputs, parameter cells, input fingerprint checks, and agreement with the supplied manuscript where available. Notebook names alone were not used as proof of finality. The exact source filename, SHA-256, renamed target, and edits for every selected notebook are listed in `workflow_inventory.json`; that file also explains all exclusions.

Saved outputs were inspected during curation and then cleared from distributed notebooks to remove data displays, machine-specific paths, and stale results. No claims are made that the notebooks have been rerun here or that every table is independently reproducible from this package.

## Source distinction that requires confirmation

The historical dependency/reconstruction notebook loads `Power_allMinMax.csv` and selects class subsets from that file. Later profiling code loads `Power_allMinMaxFinal-train.csv` explicitly. The duplication/resampling notebook can optionally check source-row membership using the former file. These are different source histories. The manuscript and response describe training-only BMRM fitting, but code from the historical notebook alone cannot substantiate that history for saved synthetic files. Obtain the exact source file hashes, original generation logs, or final generation notebook before attributing historical synthetic CSVs to a particular run. This package preserves the distinction instead of silently changing historical source code.

## Missing material

- Saved prepared scenario CSVs and original synthetic normal/attack CSVs are required locally. They are intentionally excluded from the package.
- Full preprocessing code linking raw `Power_Combine.csv` to the historical normalized files and split indices was not supplied.
- A verified final script for all manuscript statistical tables, SDV quality reports, and physical-range checks was not identified. Additional quality notebooks are included with their actual scope.
- The full sensitivity grid for CTGAN and numerical DDPM in the manuscript Appendix B was not identified in these uploads. Main baseline configurations are present; do not claim complete Appendix B replay.
- The BMRM profiling notebook uses a fixed feature partition and does not rerun the updated pairwise-dependency algorithm. The historical dependency notebook does not establish implementation of every revised Algorithm 1 condition.
- Original run manifests are needed to complete historical pins for supporting packages and to connect each notebook run to final table exports. Python kernel metadata is insufficient for this purpose.
- Authors should choose a software license and confirm the GitHub owner/repository and release citation before public release. No license has been invented for the authors' code.

## Editorial fixes made during packaging

The BMRM profiling notebook's final `report = {...}` block was supplied as Markdown beginning `##### report = {`. It is restored as a code cell. No fitted results have been invented for this block. Private path examples and installation side effects were removed; paths now resolve to the repository's local data directory. Hyperparameters, seeds, scenario construction, hard-coded saved reference metrics and input fingerprint checks are otherwise retained.

## Appropriate reproducibility statement

This is a curated collection of implementation and evaluation workflows, with selected configurations linked to manuscript outputs by saved evidence. It is not yet a verified end-to-end release reproducing every table from raw data. Final provenance, missing analysis programs and full historical environment records should be supplied before making a stronger claim.

## Separate manuscript results folder

The results folder contains figures and table images extracted directly from the supplied clean manuscript. Its sources.json records the exact PDF hash and source pages. These assets match the supplied manuscript visually and numerically by direct extraction; this does not verify that the packaged workflows regenerate them. Notebook outputs remain cleared.
