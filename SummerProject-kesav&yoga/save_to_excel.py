import sys
import os
import pandas as pd

def save_to_excel(folder_path, output_file):
    data = []
    
    # Loop through each folder in the directory
    for folder in os.listdir(folder_path):
        folder_full_path = os.path.join(folder_path, folder)
        
        if os.path.isdir(folder_full_path):
            # Construct the expected file path
            expected_file = os.path.join(folder_full_path, folder.split('_')[-1] + ".txt")
            
            if os.path.isfile(expected_file):
                with open(expected_file, 'r') as f:
                    content = f.read()
                    data.append({'Folder': folder, 'Content': content})
            else:
                print(f"File not found: {expected_file}")
                # Optionally, create the missing file with placeholder content
                with open(expected_file, 'w') as f:
                    f.write('Placeholder content')
                print(f"Created placeholder file: {expected_file}")
                data.append({'Folder': folder, 'Content': 'Placeholder content'})
    
    # Create DataFrame and save to Excel
    df = pd.DataFrame(data)
    df.to_excel(output_file, index=False)
    print(f"Data saved to {output_file}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python save_to_excel.py <folder_path> <output_file>")
    else:
        folder_path = sys.argv[1]
        output_file = sys.argv[2]
        save_to_excel(folder_path, output_file)
