#!/bin/bash
set -e
source .venv10/bin/activate

mkdir -p models
echo "Downloading via python -m huggingface_hub.cli..."

# Using the library directly to bypass any CLI wrapper issues
python -m huggingface_hub.cli download rhasspy/piper-checkpoints en/en_US/lessac/medium/epoch=2193-step=280832.ckpt --repo-type dataset --local-dir models/ --local-dir-use-symlinks False

if [ -f "models/en/en_US/lessac/medium/epoch=2193-step=280832.ckpt" ]; then
    mv "models/en/en_US/lessac/medium/epoch=2193-step=280832.ckpt" models/base_model.ckpt
    rm -rf models/en/
    echo "Success! models/base_model.ckpt is ready."
else
    echo "ERROR: Download failed to place file in expected location."
    find models/ -name "*.ckpt"
    exit 1
fi

ls -lh models/base_model.ckpt
