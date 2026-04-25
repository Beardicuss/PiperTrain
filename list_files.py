from huggingface_hub import list_repo_files
import sys

def list_files(repo_id, repo_type="dataset"):
    print(f"Listing files for {repo_id} ({repo_type})...")
    try:
        files = list_repo_files(repo_id, repo_type=repo_type)
        for f in files:
            print(f)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        list_files(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "dataset")
    else:
        list_files("NMikka/Common-Voice-Geo-Cleaned", "dataset")
