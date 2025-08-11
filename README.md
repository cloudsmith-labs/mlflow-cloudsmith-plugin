# MLflow Cloudsmith Plugin

[![CI](https://github.com/bblizniak/mlflow-cloudsmith-plugin/actions/workflows/ci.yml/badge.svg)](https://github.com/bblizniak/mlflow-cloudsmith-plugin/actions/workflows/ci.yml)
[![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Python 3.8–3.12](https://img.shields.io/badge/python-3.8%E2%80%933.12-blue.svg)](https://www.python.org/downloads/)
[![MLflow 3.x](https://img.shields.io/badge/MLflow-3.x-orange.svg)](https://mlflow.org/)

A minimal MLflow Artifact Repository plugin that stores artifacts as Cloudsmith RAW packages.

Highlights
- Seamless MLflow integration (entry point: cloudsmith://owner/repo)
- Preloads and lists artifacts with correct immediate-children semantics for the MLflow UI
- Organized via tags (mlflow, experiment-<id>, run-<id>, path-<artifact_path>)

## Install

```bash
pip install -e .
```

## Use with MLflow

```python
import os
import mlflow

os.environ["CLOUDSMITH_API_KEY"] = "<your-api-key>"
os.environ["MLFLOW_ARTIFACT_URI"] = "cloudsmith://<owner>/<repo>"

with mlflow.start_run():
   mlflow.log_param("learning_rate", 0.01)
   mlflow.log_metric("accuracy", 0.95)
   mlflow.log_artifact("model.pkl")
```

Or use the repository directly:

```python
from plugin.cloudsmith_repository import CloudsmithArtifactRepository

repo = CloudsmithArtifactRepository("cloudsmith://<owner>/<repo>")
repo.log_artifact("model.pkl", "models/production")
for info in repo.list_artifacts("models"):
   print(info.path, info.file_size, info.is_dir)
```

## URI format

```
cloudsmith://<owner>/<repository>[/<path>]
```

Examples:
- cloudsmith://my-org/ml-artifacts
- cloudsmith://my-org/ml-artifacts/experiments

## Configuration

- CLOUDSMITH_API_KEY: Cloudsmith API token (required)
- CLOUDSMITH_DEBUG: true/false to toggle verbose logging (optional)
- MLFLOW_EXPERIMENT_ID, MLFLOW_RUN_ID: used for tagging (optional)

## How it works (brief)
- Each MLflow artifact is uploaded as a Cloudsmith RAW package with preserved original filename and descriptive metadata.
- The plugin builds an in-memory tree of artifact paths and returns only immediate children for any requested subpath, matching MLflow UI browsing behavior.
- Packages are tagged for simple filtering (mlflow, experiment-*, run-*, path-* with slashes mapped to dashes).

## Artifact representation and tagging (example)

When you log artifacts during a run, each file becomes a Cloudsmith RAW package.

Example run context
- experiment_id: 123
- run_id: 0123456789abcdef0123456789abcdef
- files logged:
   - models/model.pkl
   - conda.yaml

For each file, the package will have:
- name: mlflow-<base-filename>-<run_id_first8>-<timestamp>
   - e.g., mlflow-model-01234567-1754914964
- version: "<experiment_id>+<run_id>"
   - e.g., "123+0123456789abcdef0123456789abcdef"
- filename: the original filename (e.g., model.pkl)
- description: 
   - MLflow artifact: <artifact_path> (experiment: <experiment_id>, run: <run_id>)
   - e.g., "MLflow artifact: models/model.pkl (experiment: 123, run: 0123456789abcdef0123456789abcdef)"
- tags (info):
   - mlflow
   - experiment-123
   - run-0123456789abcdef0123456789abcdef
   - path-models-model.pkl

Notes
- The description contains the authoritative artifact path used by listing and downloads.
- The path-* tag replaces slashes with dashes and is a fallback for path reconstruction.
- Listing in MLflow UI uses immediate-children semantics, so for the example above:
   - list_artifacts("") returns [models/ (dir), conda.yaml]
   - list_artifacts("models") returns [models/model.pkl]

## Testing

```bash
pytest -q
```

Integration test (opt-in):

```bash
export CLOUDSMITH_RUN_INTEGRATION=1
export CLOUDSMITH_API_KEY=...   # required
export CLOUDSMITH_TEST_OWNER=... # required
export CLOUDSMITH_TEST_REPO=...  # required
pytest -q
```

## Cleanup script (delete by run/experiment)

Use `scripts/cleanup_orphans.sh` to delete Cloudsmith RAW packages for a given run id and/or experiment id. No MLflow server is contacted. Requirements: bash, curl, jq.

Environment variables or flags:

- CLOUDSMITH_API_KEY – Cloudsmith API key (required)
- CLOUDSMITH_OWNER – Cloudsmith owner/org slug (required)
- CLOUDSMITH_REPO – Cloudsmith repo slug (required)
- RUN_ID / --run-id – MLflow run id to match (optional)
- EXPERIMENT_ID / --experiment-id – MLflow experiment id to match (optional)
- CLEANUP_CONFIRM=1 or --confirm – Perform deletion (dry-run by default)

Examples:

```bash
# Dry-run: show packages for a run-id
CLOUDSMITH_API_KEY=... CLOUDSMITH_OWNER=myorg CLOUDSMITH_REPO=myrepo \
   scripts/cleanup_orphans.sh --run-id 0123456789abcdef0123456789abcdef

# Delete for a run-id (confirm required)
CLOUDSMITH_API_KEY=... CLOUDSMITH_OWNER=myorg CLOUDSMITH_REPO=myrepo \
   scripts/cleanup_orphans.sh --run-id 0123456789abcdef0123456789abcdef --confirm

# Combine experiment-id + run-id for precise matching
CLOUDSMITH_API_KEY=... CLOUDSMITH_OWNER=myorg CLOUDSMITH_REPO=myrepo \
   scripts/cleanup_orphans.sh --experiment-id 123 --run-id 0123456789abcdef0123456789abcdef --confirm
```

## Contributing

We welcome contributions.

Set up
- Create and activate a Python environment.
- Install dev dependencies and the package in editable mode.

Run checks
- Lint/format: flake8, black --check
- Tests: pytest

Example
```bash
pip install -e .
pip install -r requirements.txt

# Lint
flake8 plugin
black --check plugin tests

# Tests
pytest -q
```

## Continuous Integration
- GitHub Actions runs flake8, black --check, and pytest with coverage on pushes and PRs.
- Python versions: 3.8, 3.9, 3.10, 3.11, 3.12.

## License

Apache License 2.0 — see [LICENSE](LICENSE).
