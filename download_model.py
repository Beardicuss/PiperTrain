import os
from huggingface_hub import hf_hub_download
import shutil

def download():
    repo_id = "rhasspy/piper-checkpoints"
    # Found Georgian Natia Medium checkpoint
    filename = "ka/ka_GE/natia/medium/epoch=5239-step=1607690.ckpt"
    local_dir = "models"
    
    print(f"Downloading {filename} from {repo_id}...")
    try:
        path = hf_hub_download(
            repo_id=repo_id,
            filename=filename,
            repo_type="dataset",
            local_dir=local_dir,
            local_dir_use_symlinks=False
        )
        dest = os.path.join(local_dir, "base_model.ckpt")
        if os.path.exists(dest):
            os.remove(dest)
        shutil.move(path, dest)
        print(f"Success! Checkpoint saved to {dest}")
        # Clean up the subfolder structure
        shutil.rmtree(os.path.join(local_dir, "ka"), ignore_errors=True)
    except Exception as e:
        print(f"Error: {e}")
        exit(1)

if __name__ == "__main__":
    download()
