import os
import shutil

def organize_folder(target_directory):
    # 1. Define folder mapping based on file extensions
    EXTENSION_MAP = {
        'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'],
        'Documents': ['.pdf', '.docx', '.doc', '.txt', '.xlsx', '.pptx', '.csv'],
        'Audio': ['.mp3', '.wav', '.m4a', '.flac'],
        'Video': ['.mp4', '.mkv', '.avi', '.mov'],
        'Archives': ['.zip', '.tar', '.gz', '.rar', '.7z'],
        'Scripts_and_Code': ['.py', '.js', '.html', '.css', '.cpp', '.java']
    }

    # 2. Change the current working directory to the target path
    if not os.path.exists(target_directory):
        print("❌ Directory does not exist.")
        return
    
    os.chdir(target_directory)

    # 3. Loop through files in the target directory
    for item in os.listdir('.'):
        # Skip directories, we only want to move files
        if os.path.isdir(item):
            continue
            
        # Get the file extension in lowercase
        file_name, file_ext = os.path.splitext(item)
        file_ext = file_ext.lower()
        
        # 4. Find the matching category for the extension
        moved = False
        for folder_name, extensions in EXTENSION_MAP.items():
            if file_ext in extensions:
                # Create the destination folder if it doesn't exist
                if not os.path.exists(folder_name):
                    os.makedirs(folder_name)
                
                # Move the file
                shutil.move(item, os.path.join(folder_name, item))
                print(f"📦 Moved: {item} -> {folder_name}/")
                moved = True
                break
                
        # 5. Put unmatched files into an 'Others' folder
        if not moved and file_ext != '':
            other_folder = 'Others'
            if not os.path.exists(other_folder):
                os.makedirs(other_folder)
            shutil.move(item, os.path.join(other_folder, item))
            print(f"📦 Moved: {item} -> {other_folder}/")

# Example usage:
# Replace the path below with your own folder path (e.g., "C:/Users/YourName/Downloads")
folder_to_clean = input("Enter the full path of the folder to organize: ")
organize_folder(folder_to_clean)
print("✨ Folder organization complete!")
