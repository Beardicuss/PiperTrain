from datasets import load_dataset

try:
    dataset = load_dataset("NMikka/Common-Voice-Geo-Cleaned", split="train")
    print(dataset.features)
    print("Dataset size:", len(dataset))
    print("Sample record:", dataset[0])
except Exception as e:
    print("Error:", e)
