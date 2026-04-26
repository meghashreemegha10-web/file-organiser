import os
import shutil
from pathlib import Path

def organize_files(target_dir):
    """
    Organizes files in the specified directory into subfolders based on file extensions.
    """
    if not os.path.exists(target_dir):
        print(f"Directory not found: {target_dir}")
        return

    # Define file type categories
    FILE_TYPES = {
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".svg", ".webp"],
        "Documents": [".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt", ".xls", ".xlsx", ".ppt", ".pptx", ".csv"],
        "Archives": [".zip", ".rar", ".7z", ".tar", ".gz", ".iso"],
        "Executables": [".exe", ".msi", ".bat", ".sh", ".cmd"],
        "Audio": [".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a"],
        "Video": [".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv"],
        "Code": [".py", ".java", ".cpp", ".c", ".js", ".html", ".css", ".php", ".json", ".xml", ".sql"],
    }
    
    # Catch-all for files not matching above
    OTHER_DIR = "Others"

    print(f"Organizing files in: {target_dir}")
    
    files_moved = 0
    
    for entry in os.scandir(target_dir):
        if entry.is_file():
            file_path = Path(entry.path)
            file_ext = file_path.suffix.lower()
            
            # Skip this script or the exe if it happens to be in the folder (unlikely if run from elsewhere, but good practice)
            if file_path.name in ["organize_files.py", "organize_files.exe"]:
                continue

            destination_folder = OTHER_DIR
            
            for category, extensions in FILE_TYPES.items():
                if file_ext in extensions:
                    destination_folder = category
                    break
            
            # Create destination folder if it doesn't exist
            dest_path = os.path.join(target_dir, destination_folder)
            try:
                os.makedirs(dest_path, exist_ok=True)
                
                # Handle duplicate filenames
                dest_file_path = os.path.join(dest_path, file_path.name)
                counter = 1
                while os.path.exists(dest_file_path):
                    stem = file_path.stem
                    dest_file_path = os.path.join(dest_path, f"{stem}_{counter}{file_ext}")
                    counter += 1

                shutil.move(entry.path, dest_file_path)
                print(f"Moved: {file_path.name} -> {destination_folder}")
                files_moved += 1
                
            except Exception as e:
                print(f"Error moving {file_path.name}: {e}")

    print(f"\nDone! Organized {files_moved} files.")
    input("Press Enter to exit...")

if __name__ == "__main__":
    # Default to user's Downloads directory
    downloads_path = os.path.expanduser("~/Downloads")
    
    # Optional: Allow user to input a path if they want, but default to Downloads as requested
    print(f"Target Directory: {downloads_path}")
    confirm = input("Organize this directory? (y/n): ").strip().lower()
    
    if confirm == 'y':
        organize_files(downloads_path)
    else:
        print("Operation cancelled.")
        input("Press Enter to exit...")
