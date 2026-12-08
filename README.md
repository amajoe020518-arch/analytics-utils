# analytics-utils

Lightweight Python statistical utility library featuring automated CI/CD testing, dependency caching, and semantic release pipelines.

## Features
- `mean(values)`: Computes arithmetic mean rounded to 2 decimal places.
- `median(values)`: Computes median for odd and even-length numeric sequences.

## CI/CD & Release Automation
- **CI Pipeline (`ci.yml`)**: Runs `pytest` across a Python 3.11 and 3.12 matrix with `pip` caching and packages deployment bundles on `main` pushes and `v*` tags.
- **Automated Releases (`release.yml` & `reusable-release.yml`)**: Automatically increments `VERSION`, updates `CHANGELOG.md`, and publishes GitHub Releases with `.tar.gz` and `.zip` assets when pull requests merge into `main`.
