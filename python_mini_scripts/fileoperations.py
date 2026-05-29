import os
from pathlib import Path


def advanced_file_manager():
    base_dir = Path("my_workspace")
    file_path = base_dir / "data_log.txt"

    print("--- Step 1: Directory Management ---")
    try:
        base_dir.mkdir(parents=True, exist_ok=True)
        print(f"Directory ready at: {base_dir.absolute()}")
    except Exception as e:
        print(f"Failed to create directory: {e}")
        return

    print("\n--- Step 2: Writing Data (Overwrite Mode) ---")
    log_entries = [
        "SYSTEM STARTUP",
        "INITIALIZING MODULES",
        "LOADING CONFIGURATION"
    ]

    try:
        with file_path.open('w', encoding='utf-8') as file:
            for entry in log_entries:
                file.write(f"{entry}\n")
        print(f"Successfully wrote {len(log_entries)} lines to {file_path.name}.")
    except IOError as e:
        print(f"Error writing to file: {e}")

    print("\n--- Step 3: Appending Data ---")
    try:
        with file_path.open('a', encoding='utf-8') as file:
            file.write("ALL SYSTEMS GO\n")
        print("Successfully appended new data.")
    except IOError as e:
        print(f"Error appending to file: {e}")

    print("\n--- Step 4: Reading and Processing Data ---")
    try:
        if file_path.exists():
            with file_path.open('r', encoding='utf-8') as file:
                lines = file.readlines()

            print(f"File contains {len(lines)} lines. Content:")
            for index, line in enumerate(lines, start=1):
                print(f"  Line {index}: {line.strip()}")
        else:
            print("Error: The file does not exist.")

    except FileNotFoundError:
        print("The specified file was not found.")
    except IOError as e:
        print(f"Error reading the file: {e}")

    print("\n--- Step 5: Cleanup (Safe Deletion) ---")
    choice = input("Do you want to delete the created file and folder? (y/n): ")

    if choice.lower() == 'y':
        try:
            if file_path.exists():
                file_path.unlink()
                print(f"Deleted file: {file_path.name}")

            if base_dir.exists() and not any(base_dir.iterdir()):
                base_dir.rmdir()
                print(f"Deleted directory: {base_dir.name}")
        except Exception as e:
            print(f"Error during cleanup: {e}")


if __name__ == "__main__":
    advanced_file_manager()