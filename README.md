# Piper Georgian Fine-Tuner 🇬🇪🎙️

![Build Status](https://img.shields.io/badge/build-passing-success)
![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.10-orange)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-production_ready-brightgreen)

> An automated, crash-resilient training pipeline for fine-tuning pristine Georgian text-to-speech models using Piper TTS and WSL.

## 📑 Table of Contents
- [Overview](#-overview)
- [✨ Features](#-features)
- [📦 Installation](#-installation)
- [🚀 Quick Start](#-quick-start)
- [📖 Documentation](#-documentation)
- [🔧 Configuration](#-configuration)
- [💡 Advanced Usage](#-advanced-usage)
- [🏗️ Architecture](#-architecture)
- [🤝 Contributing](#-contributing)
- [📄 License](#-license)

---

## 🔍 Overview

Training local Text-to-Speech models seamlessly on Windows has historically been a headache characterized by CUDA version mismatches, WSL pathing errors, and exhausted disk space. 

**Piper Georgian Fine-Tuner** is a meticulously tuned training environment that wraps the robust `piper-tts` engine. It automates the extraction and preprocessing of Georgian Common Voice datasets, handles PyTorch Lightning multi-run checkpoints silently, and actively manages your SSD space so you can train pristine high-quality `.onnx` voices without overnight crashes.

It is designed for AI researchers, hobbyists, and developers looking to generate lifelike Georgian audio (e.g., `ka_GE-hex-medium.onnx`) with minimal configuration.

---

## ✨ Features

- **Automated Checkpoint Resumption:** Never lose an epoch again. The wrapper script intelligently scans across *all* PyTorch Lightning version directories (`version_*`) to always resume from your true latest state, eliminating silent fallbacks.
- **Aggressive Disk Watchdog:** Handled by a background `cleanup_checkpoints.py` daemon. It detects when your drive space dips below 3GB and aggressively prunes massive `.ckpt` files, saving you from fatal `No space left on device` crashes.
- **Broken Phonemizer Bypass:** Out-of-the-box WSL Ubuntu installations often contain a corrupted `espeak-ng` system package. Our synthesis tester bypasses the system entirely and dynamically links `piper_phonemize` through Python.
- **High-Fidelity Audio Profile:** Optimized for 22050Hz, 16-bit Mono output, specifically tailored to handle the complex phonemes of the Georgian alphabet via the `ka` espeak voice map.

---

## 📦 Installation

This pipeline requires a Windows Subsystem for Linux (WSL2) environment or native Linux, plus an NVIDIA GPU with sufficient VRAM (8GB+ recommended, e.g., RTX 4060).

**1. Clone the repository:**
```bash
git clone https://github.com/DanTe/piper-georgian-trainer.git
cd piper-georgian-trainer
```

**2. Create and activate a Virtual Environment:**
```bash
python3 -m venv .venv10
source .venv10/bin/activate
```

**3. Install Dependencies:**
```bash
pip install -r requirements.txt
```

*(Ensure you have system dependencies installed: `sudo apt-get install python3-dev espeak-ng build-essential`)*

---

## 🚀 Quick Start

**Fine-Tuning the Model**
Start the main training loop in your activated environment:

```bash
bash train.sh
```
*The script will automatically detect existing datasets, initialize the disk watchdog, and begin the PyTorch Lightning loop.*

**Evaluating the Voice**
To test your latest checkpoint with a Georgian sentence:

```bash
bash preview.sh
```
This automatically locates your deepest checkpoint, exports a temporary ONNX model, and synthesizes `preview_output.wav`.

---

## 📖 Documentation

This README serves as the primary documentation interface. For deep dives into the core Piper implementation and VITS logic, refer to the official [Piper Repository](https://github.com/rhasspy/piper).

---

## 🔧 Configuration

The training behavior relies heavily on the `train.sh` parameters and the base `config.json`. 

Key adjustable flags in `train.sh`:
- `--batch-size 8`: Lower this to 4 if you experience Out Of Memory (OOM) errors on 6GB GPUs.
- `--checkpoint-epochs 50`: Frequency of model saves.
- `--max_epochs 6500`: Target quality goal. 5000+ is recommended for clear speech.

---

## 💡 Advanced Usage

### Manual ONNX Export
When you hit your target epoch, you can manually export your production-ready model:

```bash
python3 -m piper_train.export_onnx \
  dataset/training/lightning_logs/version_1/checkpoints/epoch=5349-step=1681390.ckpt \
  ka_GE-hex-medium.onnx

# Copy the config to complete the package
cp dataset/training/config.json ka_GE-hex-medium.onnx.json
```

These two files can now be dropped into any application supporting Piper bindings (Web, Raspberry Pi, Android).

---

## 🏗️ Architecture

```
piper-georgian-trainer/
├── .venv10/                    # Isolated Python runtime
├── dataset/
│   ├── training/               # Configs and Lightning logs
│   ├── wavs/                   # Preprocessed 22kHZ Mono audio
│   └── metadata.csv            # Speaker IDs and Georgian transcriptions
├── cleanup_checkpoints.py      # Background disk space watchdog
├── train.sh                    # Multi-run auto-resuming entrypoint
├── test_audio.py               # Custom ONNX phonemize-bypassing evaluator
└── preview.sh                  # One-click evaluation script
```

---

## 🤝 Contributing

We welcome contributions! Please check out our [Contributing Guide](.github/CONTRIBUTING.md) to understand how to format your code, create PRs, and work with our issue templates. Be sure to review our [Code of Conduct](.github/CODE_OF_CONDUCT.md).

---

## 📄 License

This project is licensed under the [MIT License](LICENSE) - see the `LICENSE` file for details.
You are free to use, modify, and distribute this software for commercial and non-commercial purposes.

---

## 💬 Support

- **Bug Reports:** Please use the GitHub Issues tab.
- **Discussions:** Feel free to open a Discussion thread for setup questions or dataset structuring advice.
