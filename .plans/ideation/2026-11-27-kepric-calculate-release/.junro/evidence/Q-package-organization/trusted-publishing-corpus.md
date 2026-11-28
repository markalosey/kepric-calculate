<!-- The trusted-publishing corpus (the fetched canon, 2026-11-28): docs.pypi.org/trusted-publishers/ + adding-a-publisher + the pypa/gh-action-pypi-publish README + PyPA's GitHub-Actions publishing guide — four authoritative sources, fetched the same sitting. Carried verbatim where load-bearing. -->

# The trusted-publishing corpus — the current best practice (fetched)

## The mechanism (PyPI's own docs)
OIDC: GitHub Actions is an OIDC identity provider; the project trusts a (owner, repo, workflow-filename, environment) configuration; the workflow submits a short-lived token; PyPI mints a 15-minute project-scoped API token. NO manually-created API tokens, NO secrets in the tree — the only manual step is configuring the publisher on PyPI.

## The PyPI-side form (the collaborator's hand — a NEW project, the pending-publisher path)
At https://pypi.org/manage/account/publishing/ — the fields: PyPI project name `kepric-calculate`; the GitHub repository owner `markalosey`; the repository name `kepric-calculate`; the workflow filename `release.yml`; the environment name `pypi` (optional but strongly recommended). Click Add → the pending publisher is registered; the project is created automatically on first use.

## The GitHub-side form (the collaborator's hand)
The environment `pypi` at the repo settings, with **manual approval required on each run** (PyPA's guide, emphatic: "For security reasons, you must require manual approval on each run for the pypi environment") — the environment's protection rules: required reviewers (the collaborator themselves).

## The workflow's canon shape (the PyPA guide + the action's README)
**THE BUILD/PUBLISH SEPARATION — A HARD RECOMMENDATION, NOT A STYLE**: the action does NOT build ("Users are responsible for preparing dists... in a separate GitHub Actions CI/CD job running before the one where they call this action and having restricted permissions"); the security rationale explicit: "only set the id-token: write permission in the job that does publishing, not globally. Also, try to separate building from publishing — this makes sure that any scripts maliciously injected into the build or test environment won't be able to elevate privileges while flying under the radar." THE SHAPE: build job (restricted) → upload-artifact → publish job (needs: build; the ONLY job with permissions: id-token: write; environment: pypi; download-artifact; `pypa/gh-action-pypi-publish@release/v1`).

### The guide's own workflow skeleton (current majors, verbatim-shaped)
- `on: push` (the tag filter at the publish job: `if: startsWith(github.ref, 'refs/tags/')`)
- build: `actions/checkout@v6` **with `persist-credentials: false`** (the hardening datum) + `actions/setup-python@v6` + `pip install build` + `python -m build` + `actions/upload-artifact@v5` (name: python-package-distributions, path: dist/)
- publish-to-pypi: `needs: [build]`, ubuntu-latest, `environment: {name: pypi, url: https://pypi.org/p/kepric-calculate/}`, `permissions: {id-token: write}`, `actions/download-artifact@v6`, `pypa/gh-action-pypi-publish@release/v1`

## The action's law (the README's emphatic notes)
- Pin `@release/v1` (the master branch SUNSET); an exact tag or full SHA + Dependabot the stronger pin.
- **Attestations ON BY DEFAULT (PEP 740, Sigstore)**: "Generating and uploading digital attestations for all the distribution files and uploading them all together is now on by default for all projects using Trusted Publishing" — nothing to configure; the OIDC identity signing both the publish and the attestations.
- Trusted publishing CANNOT fire from reusable workflows (a top-level workflow job required — our release.yml is top-level); the action is docker-based → GNU/Linux jobs only (ubuntu-latest); one publish call per job; `twine check` rides before upload by default (verify-metadata); skip-existing NOT recommended for PyPI (fail loudly on duplicates).

## The stronger form the corpus gifts (priced at the research)
**THE SUITE AGAINST THE BUILT WHEEL**: the test job checks out the tree, downloads the built artifacts, installs THE WHEEL (+ the mcp extra for the smoke), and runs the full suite against the installed artifact — **the artifact that ships is the artifact tested** (the src-layout law's ultimate form; the "test the wrong copy" class closed at the publish boundary). The publish job needs BOTH the build and the test jobs green.

## The tree-side form (composed against this corpus)
`.github/workflows/release.yml` — three jobs: build (checkout@v6 persist-credentials: false; setup-python@v6; pip install build; python -m build; upload-artifact@v5) → test (checkout; setup-python; download-artifact; pip install dist/*.whl[mcp] + pytest; the KAT + the smoke against the installed wheel) → publish-to-pypi (needs: [build, test]; the tag filter; environment pypi; id-token: write; download-artifact; gh-action-pypi-publish@release/v1). The uv alternative named (uv build + the suite via uv) — the guide's pypa/build form recommended (the documented universal shape).

*Fetch provenance: docs.pypi.org/trusted-publishers/, docs.pypi.org/trusted-publishers/adding-a-publisher/, github.com/pypa/gh-action-pypi-publish (the README), packaging.python.org/en/latest/guides/publishing-package-distribution-releases-using-github-actions-ci-cd-workflows/ — 2026-11-28, the web leg live (FR-MEM-0009/0012 cured).*
