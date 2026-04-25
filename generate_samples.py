from datasets import load_dataset, Audio
import soundfile as sf
import os

def generate_samples():
    samples_dir = os.path.join('dataset', 'samples')
    os.makedirs(samples_dir, exist_ok=True)
    
    print("Loading dataset (streaming mode)...")
    ds = load_dataset("NMikka/Common-Voice-Geo-Cleaned", split="train", streaming=True)
    ds = ds.cast_column("audio", Audio(sampling_rate=22050))
    
    seen_speakers = set()
    target_speakers = set(range(12)) # 0 to 11
    
    print("Extracting 1 sample per speaker...")
    # Iterate over the stream
    for row in ds:
        spk_id = row.get('speaker_id')
        
        # Check if we have seen this speaker already
        if spk_id is not None:
            spk_id = int(spk_id)
            if spk_id in target_speakers and spk_id not in seen_speakers:
                audio = row['audio']
                y = audio['array']
                
                filename = f"speaker_{spk_id}.wav"
                filepath = os.path.join(samples_dir, filename)
                
                sf.write(filepath, y, 22050, subtype='PCM_16')
                
                seen_speakers.add(spk_id)
                print(f"Saved: {filename}")
                
                # Stop if we found all 12
                if set(seen_speakers) == set(target_speakers):
                    break

    print(f"\nDone! Finished exporting samples for {len(seen_speakers)} speakers.")

if __name__ == '__main__':
    generate_samples()
