#!/bin/bash
set -e
source .venv10/bin/activate

# Fix WSL2 CUDA library discovery
export LD_LIBRARY_PATH=/usr/lib/wsl/lib:${LD_LIBRARY_PATH:-}

echo "======================================"
echo "    PIPER PREPROCESS & TRAINING       "
echo "======================================"

# ── Step 1: Preprocess ──────────────────────────────────────────
# Only re-runs phonemization if needed (cached .pt files skip quickly)
echo "Step 1: Preprocessing dataset into acoustic features..."
mkdir -p dataset/training/
python -m piper_train.preprocess \
  --language ka \
  --input-dir dataset/ \
  --output-dir dataset/training/ \
  --dataset-format ljspeech \
  --single-speaker \
  --sample-rate 22050

echo "Config file is ready at dataset/training/config.json!"

# ── Step 2: Disk watchdog ───────────────────────────────────────
echo "Step 2: Starting background checkpoint cleaner..."
pkill -f cleanup_checkpoints.py || true
python cleanup_checkpoints.py &

# ── Step 3: Training ────────────────────────────────────────────
echo "Step 3: Starting training loop."
echo "  GPU:        RTX 4060 (8 GB)"

# Find the latest checkpoint (if any) to resume from
CHECKPOINT="models/base_model.ckpt"
# Sort by time, get newest .ckpt file across all runs
LATEST_CKPT=$(ls -t dataset/training/lightning_logs/version_*/checkpoints/*.ckpt 2>/dev/null | head -n 1)

if [ ! -z "$LATEST_CKPT" ]; then
    CHECKPOINT="$LATEST_CKPT"
    echo "  Resuming from: $CHECKPOINT"
else
    echo "  Fine-tuning from: $CHECKPOINT"
fi

echo "  Precision:  FP32 (stable, FP16 incompatible with mel spectrogram)"
echo "  Batch size: 8"
echo "  Fine-tune:  ~1260 epochs (5240 → 6500)"
echo "  Checkpoint: every 50 epochs"
echo ""
echo "Training started at $(date). Press Ctrl+C to stop gracefully."
echo ""

python -m piper_train \
    --dataset-dir dataset/training/ \
    --accelerator gpu \
    --devices 1 \
    --batch-size 8 \
    --validation-split 0.05 \
    --num-test-examples 0 \
    --max_epochs 6500 \
    --resume_from_checkpoint "$CHECKPOINT" \
    --checkpoint-epochs 50

pkill -f cleanup_checkpoints.py || true
echo ""
echo "======================================"
echo "  TRAINING COMPLETE!"
echo "  Run 'wsl bash preview.sh' to test."
echo "======================================"
