#!/bin/bash
set -e
source .venv10/bin/activate

# Allow testing the base model if no training checkpoints exist yet
LATEST_CKPT=$(ls -t dataset/training/lightning_logs/version_*/checkpoints/*.ckpt 2>/dev/null | head -n 1)

if [ -z "$LATEST_CKPT" ]; then
    echo "No training checkpoints found yet."
    echo "Testing the BASE model instead (models/base_model.ckpt)..."
    LATEST_CKPT="models/base_model.ckpt"
fi

echo "Using checkpoint: $LATEST_CKPT"
echo "Exporting to ONNX..."
python -m piper_train.export_onnx "$LATEST_CKPT" preview.onnx

echo "Generating test audio..."
python3 test_audio.py preview.onnx

echo ""
echo "======================================"
echo "  Done! Listen to 'preview_output.wav'"
echo "  Checkpoint used: $LATEST_CKPT"
echo "======================================"
