import os
import sys

def extract_filenames():
    print("=" * 60)
    print("         FILENAME EXTRACTOR")
    print("=" * 60)
    print()
    
    # Prompt 1: Get the source folder path
    while True:
        folder_path = input("Enter the folder path where files are located:\n> ").strip()
        
        # Remove quotes if user copied path with quotes
        folder_path = folder_path.strip('"').strip("'")
        
        if os.path.exists(folder_path) and os.path.isdir(folder_path):
            break
        else:
            print("✗ Invalid folder path. Please try again.\n")
    
    print(f"✓ Source folder: {folder_path}\n")
    
    # Prompt 2: Get the output folder path
    while True:
        output_folder = input("Enter the folder path where the txt file should be saved:\n> ").strip()
        
        # Remove quotes if user copied path with quotes
        output_folder = output_folder.strip('"').strip("'")
        
        if os.path.exists(output_folder) and os.path.isdir(output_folder):
            break
        else:
            print("✗ Invalid folder path. Please try again.\n")
    
    print(f"✓ Output folder: {output_folder}\n")
    
    # Prompt 3: Get the output file name
    while True:
        filename = input("Enter the name for the txt file (without extension):\n> ").strip()
        
        if filename:
            # Remove .txt extension if user added it
            if filename.lower().endswith('.txt'):
                filename = filename[:-4]
            
            # Add .txt extension
            filename = filename + ".txt"
            break
        else:
            print("✗ Filename cannot be empty. Please try again.\n")
    
    print(f"✓ Output file name: {filename}\n")
    
    # Define output file path
    output_file = os.path.join(output_folder, filename)
    
    try:
        # Get all files in the folder
        all_items = os.listdir(folder_path)
        
        # Filter to get only files (not directories)
        filenames = [f for f in all_items 
                    if os.path.isfile(os.path.join(folder_path, f))]
        
        # Sort filenames
        filenames.sort()
        
        # Write to text file
        with open(output_file, 'w', encoding='utf-8') as f:
            for filename in filenames:
                f.write(filename + '\n')
        
        print("=" * 60)
        print(f"✓ SUCCESS!")
        print(f"✓ Extracted {len(filenames)} filenames")
        print(f"✓ Saved to: {output_file}")
        print("=" * 60)
        
    except Exception as e:
        print("=" * 60)
        print(f"✗ ERROR: {str(e)}")
        print("=" * 60)
    
    # Keep window open
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    extract_filenames()
