# Publishing to GitHub

Suggested repository name: `bmrm-scada-reproducibility`.

Review `PROVENANCE.md`, choose an authors' code license, and run static validation before publishing. The following commands create a new public repository on the authenticated GitHub account if the author chooses public release:

```bash
git init
git add .
git commit -m "Add curated BMRM implementation and evaluation workflows"
gh auth login
gh repo create bmrm-scada-reproducibility --public --source=. --remote=origin --push
```

For an existing repository, use its remote instead of creating another one. Add a stable release tag once final provenance and software records are ready. Include the actual repository or release URL in the manuscript only after publication. Keep datasets and generated notebook outputs excluded. Do not claim all manuscript tables are reproduced until the missing materials listed in PROVENANCE.md are resolved.
