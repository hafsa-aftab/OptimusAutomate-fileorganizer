import os
import shutil
from datetime import datetime

# Folder to organize
SOURCE_FOLDER = "test_files"

# Dry run mode
DRY_RUN = False


def log_action(message):
    with open("file_log.txt", "a") as log:
        log.write(f"{datetime.now()} - {message}\n")


def organize_files():
    # Custom rules
    rules = {
        ".pdf": "Documents",
        ".txt": "TextFiles",
        ".jpg": "Images",
        ".png": "Images",
        ".csv": "DataFiles"
    }

    for filename in os.listdir(SOURCE_FOLDER):

        file_path = os.path.join(SOURCE_FOLDER, filename)

        if os.path.isfile(file_path):

            extension = os.path.splitext(filename)[1].lower()

            folder_name = rules.get(extension, "Others")

            destination_folder = os.path.join(
                SOURCE_FOLDER,
                folder_name
            )

            destination_path = os.path.join(
                destination_folder,
                filename
            )

            if DRY_RUN:
                print(f"[DRY RUN] Move {filename} -> {folder_name}")
                log_action(
                    f"[DRY RUN] Move {filename} -> {folder_name}"
                )

            else:
                os.makedirs(destination_folder, exist_ok=True)

                shutil.move(
                    file_path,
                    destination_path
                )

                print(
                    f"Moved {filename} -> {folder_name}"
                )

                log_action(
                    f"Moved {filename} -> {folder_name}"
                )


organize_files()