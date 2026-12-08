from pathlib import Path
import shutil

# Organizes files in a folder into categories based on file extension.
CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"},
    "Videos": {".mp4", ".mov", ".avi", ".mkv"},
    "Audio": {".mp3", ".wav", ".aac", ".m4a"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".js", ".html", ".css", ".java", ".cpp", ".c"}
}

def organize_folder(folder_path):
    folder = Path(folder_path).expanduser()
    if not folder.exists() or not folder.is_dir():
        print("The folder path does not exist or is not a directory.")
        return

    moved_count = 0
    for file_path in folder.iterdir():
        if not file_path.is_file() or file_path.name == Path(__file__).name:
            continue

        category = "Others"
        for name, extensions in CATEGORIES.items():
            if file_path.suffix.lower() in extensions:
                category = name
                break

        destination_folder = folder / category
        destination_folder.mkdir(exist_ok=True)
        destination = destination_folder / file_path.name

        # Avoid overwriting a file with the same name.
        counter = 1
        while destination.exists():
            destination = destination_folder / f"{file_path.stem}_{counter}{file_path.suffix}"
            counter += 1

        shutil.move(str(file_path), str(destination))
        print(f"Moved: {file_path.name} -> {category}/")
        moved_count += 1

    print(f"\nCompleted. {moved_count} file(s) organized.")

if __name__ == "__main__":
    print("=== PYTHON FILE ORGANIZER ===")
    target = input("Enter the folder path to organize: ").strip().strip('"')
    confirm = input(f"This will move files inside '{target}'. Continue? (y/n): ").strip().lower()
    if confirm == "y":
        organize_folder(target)
    else:
        print("Operation cancelled. No files were moved.")
