# Contributing to Piper Georgian Fine-Tuner

First off, thank you for considering contributing to the Piper Georgian Fine-Tuner project! It's people like you that make the open-source NLP and TTS communities thrive.

Please read our [Code of Conduct](CODE_OF_CONDUCT.md) before contributing to ensure a welcoming and inclusive environment for everyone.

## Ways to Contribute

There are many ways you can contribute, even if you don't write code:
* **Bug Reports:** If the WSL pipeline breaks or audio artifacts appear, let us know!
* **Feature Requests:** Ideas for new automated scripts or dataset handling.
* **Documentation:** Typo fixes, expanding the README, or writing tutorials.
* **Code:** Fixing bugs, enhancing the watchdog scripts, or optimizing the ONNX export.

## Reporting Bugs

When reporting a bug, please use our bug report template and include:
* **Environment details:** Are you on WSL2 (Ubuntu), native Linux, or macOS?
* **GPU details:** e.g., RTX 4060, driver version, memory size.
* **Steps to reproduce:** Please be specific (e.g., "I ran `train.sh` and it crashed at epoch 50").
* **Expected vs. Actual behavior.**
* **Logs:** Attach any terminal output or `events.out.tfevents` stack traces.

## Suggesting Features

If you have a workflow improvement (like adding support for multi-speaker embeddings), please check existing issues first. If it's new, open a feature request issue using the template and describe:
* The problem you are trying to solve.
* Your proposed solution.
* Any alternative methods you've considered.

## Development Setup

1. **Fork & Clone:**
   ```bash
   git clone https://github.com/yourusername/piper-georgian-trainer.git
   cd piper-georgian-trainer
   ```

2. **Environment Setup (WSL / Native Linux):**
   ```bash
   python3 -m venv .venv10
   source .venv10/bin/activate
   pip install -r requirements.txt
   ```

3. **Verify Espeak-NG bypass:**
   If you are testing the synthesis generation, ensure you have run the patched version of `test_audio.py` since the system `espeak-ng` packages on WSL are often corrupted.

## Making Changes

### Branch Naming Convention
Please use the following format: `type/short-description`
* `feat/onnx-optimizer`
* `fix/wsl-pathing`
* `docs/readme-update`

### Commit Message Convention (Conventional Commits)
Provide clean, concise commit messages:
* `feat: added auto-resume logic to train.sh`
* `fix: corrected version search in lightning_logs wildcard`
* `docs: clarified WSL setup requirements`
* `chore: updated .gitignore`

### Linting and Formatting
We use standard Python formatting tools. Before submitting a PR, ensure your script changes comply with `flake8` and `black`:
```bash
black .
flake8 .
```

## Submitting a Pull Request

1. Push your changes to your fork.
2. Open a Pull Request against the `main` branch of this repository.
3. Fill out the Pull Request template completely.
4. Ensure all CI checks (if any) are passing.

### What to Expect
Maintainers generally review PRs within 48 hours. Expect constructive feedback and be prepared to make minor adjustments to your code. 

## Getting Help

If you're stuck, feel free to open a Discussion on GitHub or reach out via issue tickets marked as "question". We are happy to help!
