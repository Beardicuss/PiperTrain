"""
Disk-aware checkpoint watchdog for Piper training.
- Keeps only the latest N checkpoints (default: 2).
- If free disk space drops below a threshold, aggressively deletes all but the latest.
- Runs in the background during training.
"""
import os
import time
import glob
import shutil

LOGS_DIR = "lightning_logs"
KEEP = 2                    # Number of checkpoints to keep normally
MIN_FREE_GB = 3.0           # Emergency threshold: keep only 1 if below this
CHECK_INTERVAL = 30         # Seconds between checks


def get_free_gb():
    """Return free disk space in GB for the partition where we're running."""
    st = os.statvfs(".")
    return (st.f_bavail * st.f_frsize) / (1024 ** 3)


def get_checkpoints():
    """Return list of .ckpt files sorted oldest-first, excluding base_model."""
    files = glob.glob(os.path.join(LOGS_DIR, "**/*.ckpt"), recursive=True)
    files = [f for f in files if "base_model" not in f]
    files.sort(key=os.path.getmtime)
    return files


def clean(keep):
    """Delete all but the latest `keep` checkpoints."""
    files = get_checkpoints()
    if len(files) <= keep:
        return
    for f in files[:-keep]:
        try:
            size_mb = os.path.getsize(f) / (1024 ** 2)
            os.remove(f)
            print(f"[cleanup] Deleted {f} ({size_mb:.0f} MB)")
        except Exception:
            pass


if __name__ == "__main__":
    print(f"[cleanup] Watchdog started — keep={KEEP}, min_free={MIN_FREE_GB} GB, "
          f"interval={CHECK_INTERVAL}s")
    while True:
        try:
            free = get_free_gb()
            if free < MIN_FREE_GB:
                print(f"[cleanup] ⚠ LOW DISK: {free:.1f} GB free — keeping only 1 checkpoint!")
                clean(keep=1)
            else:
                clean(keep=KEEP)
        except Exception as e:
            print(f"[cleanup] Error: {e}")
        time.sleep(CHECK_INTERVAL)
