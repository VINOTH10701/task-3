import os
import shutil

print("================================")
print("       FILE ORGANIZER")
print("================================")

# Get source and destination folders
source_folder = input("\nEnter source folder path: ")

destination_folder = input("Enter destination folder path: ")

# Check whether source folder exists
if not os.path.isdir(source_folder):

    print("\nSource folder does not exist!")

else:

    # Create destination folder if it doesn't exist
    os.makedirs(destination_folder, exist_ok=True)

    moved_files = 0

    # Read files from source folder
    for filename in os.listdir(source_folder):

        # Check whether the file is a JPG image
        if filename.lower().endswith(".jpg"):

            source_path = os.path.join(source_folder, filename)

            destination_path = os.path.join(
                destination_folder, filename
            )

            # Check whether it is a file
            if os.path.isfile(source_path):

                # Avoid overwriting existing files
                if os.path.exists(destination_path):
                    print("Skipped:", filename)
                    continue

                # Move the file
                shutil.move(source_path, destination_path)

                print("Moved:", filename)

                moved_files += 1

    print("\n================================")
    print("       AUTOMATION COMPLETED")
    print("================================")

    print("Total JPG files moved:", moved_files)

    print("Files successfully organized!")
