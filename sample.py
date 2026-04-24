import os
import shutil

# Path to Abhijeet folder (change if needed)
base_path = r"C:\Users\Prime\Desktop"

# Destination folders
work_folder = os.path.join(base_path, "work")
pdf_folder = os.path.join(base_path, "pdf")
ppt_folder = os.path.join(base_path, "ppt")

# Create folders if not exist
os.makedirs(work_folder, exist_ok=True)
os.makedirs(pdf_folder, exist_ok=True)
os.makedirs(ppt_folder, exist_ok=True)

def move_with_rename(src, dest_folder):
    """Move file/folder safely without overwriting"""
    name = os.path.basename(src)
    dest = os.path.join(dest_folder, name)

    counter = 1
    while os.path.exists(dest):
        name_part, ext = os.path.splitext(name)
        dest = os.path.join(
            dest_folder,
            f"{name_part}_{counter}{ext}"
        )
        counter += 1

    shutil.move(src, dest)

# Loop through items
for item in os.listdir(base_path):
    item_path = os.path.join(base_path, item)

    # Skip destination folders
    if item in ["work", "pdf", "ppt"]:
        continue

    # Move folders → work
    if os.path.isdir(item_path):
        move_with_rename(item_path, work_folder)

    # Move PDFs
    elif item.lower().endswith(".pdf"):
        move_with_rename(item_path, pdf_folder)

    # Move PPT files
    elif item.lower().endswith((".ppt", ".pptx")):
        move_with_rename(item_path, ppt_folder)

print("Organization completed.")