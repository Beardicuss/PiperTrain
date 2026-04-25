from datasets import load_dataset, Audio
import soundfile as sf
import os
import csv
import shutil

def prepare():
    wavs_dir = os.path.join('dataset', 'wavs')
    
    # Remove existing wavs to clear out Speaker 11
    if os.path.exists(wavs_dir):
        print("Clearing old wavs...")
        shutil.rmtree(wavs_dir)
    os.makedirs(wavs_dir, exist_ok=True)
    
    print("Loading dataset (streaming mode)...")
    ds = load_dataset("NMikka/Common-Voice-Geo-Cleaned", split="train", streaming=True)
    
    print("Casting audio sampling rate to 22050Hz...")
    ds = ds.cast_column("audio", Audio(sampling_rate=22050))
    
    metadata = []
    
    print("Processing items for speaker 3... This may take a while as it scans the dataset.")
    for i, row in enumerate(ds):
        spk_id = row.get('speaker_id')
        
        # Check if it's speaker 3
        if spk_id == 3 or str(spk_id) == '3':
            audio = row['audio']
            y = audio['array']
            text = row['text']
            
            # Using sequential index for clean filenames
            filename = f"spk3_{len(metadata):06d}.wav"
            filepath = os.path.join(wavs_dir, filename)
            
            sf.write(filepath, y, 22050, subtype='PCM_16')
            
            metadata.append([filename, 3, text])
            
            # Reduce console spam
            if len(metadata) % 100 == 0 and len(metadata) > 0:
                print(f"Saved {len(metadata)} samples so far...")

    file_count = len(metadata)
    if file_count > 0:
        meta_filepath = os.path.join('dataset', 'metadata.csv')
        with open(meta_filepath, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f, delimiter='|')
            for m in metadata:
                writer.writerow(m)
        print(f"\nDone! Finished exporting {file_count} samples for Speaker 3.")
    else:
        print("\nDone! No samples found for Speaker 3.")

if __name__ == '__main__':
    prepare()
