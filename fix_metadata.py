import os
import csv

def fix_metadata():
    csv_path = os.path.join('dataset', 'metadata.csv')
    if not os.path.exists(csv_path):
        print("metadata.csv not found!")
        return

    # Read original metadata
    new_rows = []
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.reader(f, delimiter='|')
        for row in reader:
            if len(row) == 3:
                # Assuming format: filename | spk_id | text
                new_rows.append([row[0], row[2]])
            else:
                new_rows.append(row)

    # Overwrite as LJSpeech format (id|text)
    with open(csv_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f, delimiter='|')
        for row in new_rows:
            writer.writerow(row)
            
    print(f"Fixed {len(new_rows)} rows in metadata.csv to LJSpeech single-speaker format!")

if __name__ == '__main__':
    fix_metadata()
