#!/bin/bash
set -e

echo "Starting Piper Trainer Setup..."
source .venv10/bin/activate

# 1. Clone Piper repo if it doesn't exist
if [ ! -d "piper" ]; then
    echo "Cloning official Piper repository..."
    git clone https://github.com/rhasspy/piper.git
fi

# 2. Install Piper dependencies
echo "Installing training dependencies..."
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
pip install pytorch-lightning==1.9.5
pip install tensorboard
cd piper/src/python
pip install -e .
pip install librosa soundfile datasets # ensure audio libs

# 3. Download base checkpoint for tuning
cd ../../../
mkdir -p models
if [ ! -f "models/base_model.ckpt" ]; then
    echo "Downloading English base checkpoint (lessac medium) via huggingface-cli..."
    source .venv10/bin/activate
    huggingface-cli download rhasspy/piper-checkpoints KaW/ ka_GE-ka_GE-clean-medium.ckpt --local-dir models/ --local-dir-use-symlinks False
    mv models/ka_GE-ka_GE-clean-medium.ckpt models/base_model.ckpt
fi

echo "==================="
echo "Setup Complete!"
echo "Next: Data Preprocessing"
