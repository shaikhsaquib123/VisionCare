import os
import shutil
import random
import zipfile

def copy_images(src, dst, limit):
    if not os.path.exists(src):
        print(f"Source {src} does not exist")
        return
    images = os.listdir(src)
    print(f"Source {src} has {len(images)} images")
    random.shuffle(images)
    images = images[:limit]

    os.makedirs(dst, exist_ok=True)

    for img in images:
        shutil.copy(os.path.join(src, img), os.path.join(dst, img))
    print(f"Copied {len(images)} images to {dst}")


# ---------- PATHS (CHANGE ONLY ROOT FOLDERS) ----------

# ZIP file locations (point these to your .zip files)
dr_zip = r"C:/Users/bristy biman/Downloads/archive(3).zip"
glaucoma_zip = r"C:/Users/bristy biman/Downloads/archive(1).zip"
cataract_zip = r"C:/Users/bristy biman/Downloads/archive(2).zip"

# Internal folders inside each archive
DR_INTERNAL = os.path.join('colored_images')
GLAUCOMA_INTERNAL = os.path.join('RIM-ONE_DL_images', 'partitioned_randomly')
CATARACT_INTERNAL = os.path.join('processed_images')

# Extraction targets: extract each zip to a folder with the same name as the zip (without .zip)
def extract_zip_to_dir(zip_path):
    extract_dir = os.path.splitext(zip_path)[0]
    if not os.path.exists(zip_path):
        return extract_dir

    # If extraction target already exists and is non-empty, skip re-extracting
    if os.path.isdir(extract_dir) and os.listdir(extract_dir):
        print(f"Skipping extraction for {zip_path}; {extract_dir} already exists")
        return extract_dir

    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_dir)
    print(f"Extracted {zip_path} to {extract_dir}")
    try:
        print("Contents:", os.listdir(extract_dir))
    except Exception:
        pass
    return extract_dir

dr_extract_dir = extract_zip_to_dir(dr_zip)
glaucoma_extract_dir = extract_zip_to_dir(glaucoma_zip)
cataract_extract_dir = extract_zip_to_dir(cataract_zip)

# Now set the paths pointing to the internal folders inside the extracted dirs
DR_PATH = os.path.join(dr_extract_dir, DR_INTERNAL)
GLAUCOMA_PATH = os.path.join(glaucoma_extract_dir, GLAUCOMA_INTERNAL)
CATARACT_PATH = os.path.join(cataract_extract_dir, CATARACT_INTERNAL)

# If an expected internal folder is missing (partial extraction), re-extract that zip to ensure completeness
def ensure_internal(zip_path, extract_dir, internal_relpath):
    internal_full = os.path.join(extract_dir, internal_relpath)
    if not os.path.exists(internal_full):
        print(f"Expected internal path {internal_full} missing — re-extracting {zip_path}")
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(extract_dir)
        print(f"Re-extracted {zip_path} to {extract_dir}")

ensure_internal(dr_zip, dr_extract_dir, DR_INTERNAL)
ensure_internal(glaucoma_zip, glaucoma_extract_dir, GLAUCOMA_INTERNAL)
ensure_internal(cataract_zip, cataract_extract_dir, CATARACT_INTERNAL)

BASE_DST = "dataset"

TRAIN_LIMIT = 200
VAL_LIMIT = 50

# ---------- DIABETIC RETINOPATHY ----------
for folder in ["Mild", "Moderate", "Severe", "Proliferate_DR"]:
    copy_images(
        os.path.join(DR_PATH, folder),
        f"{BASE_DST}/train/diabetic_retinopathy",
        TRAIN_LIMIT // 4
    )

for folder in ["Mild", "Moderate", "Severe", "Proliferate_DR"]:
    copy_images(
        os.path.join(DR_PATH, folder),
        f"{BASE_DST}/val/diabetic_retinopathy",
        VAL_LIMIT // 4
    )

copy_images(
    os.path.join(DR_PATH, "no_dr"),
    f"{BASE_DST}/train/normal",
    TRAIN_LIMIT
)

# ---------- GLAUCOMA ----------
copy_images(
    os.path.join(GLAUCOMA_PATH, "training_set/glaucoma"),
    f"{BASE_DST}/train/glaucoma",
    TRAIN_LIMIT
)

# copy_images(
#     os.path.join(GLAUCOMA_PATH, "training_set/normal"),
#     f"{BASE_DST}/train/normal",
#     TRAIN_LIMIT
# )

copy_images(
    os.path.join(GLAUCOMA_PATH, "test_set/glaucoma"),
    f"{BASE_DST}/val/glaucoma",
    VAL_LIMIT
)

copy_images(
    os.path.join(GLAUCOMA_PATH, "test_set/normal"),
    f"{BASE_DST}/val/normal",
    VAL_LIMIT
)

# ---------- CATARACT ----------
copy_images(
    os.path.join(CATARACT_PATH, "train/cataract"),
    f"{BASE_DST}/train/cataract",
    TRAIN_LIMIT
)

# copy_images(
#     os.path.join(CATARACT_PATH, "train/normal"),
#     f"{BASE_DST}/train/normal",
#     TRAIN_LIMIT
# )

copy_images(
    os.path.join(CATARACT_PATH, "test/cataract"),
    f"{BASE_DST}/val/cataract",
    VAL_LIMIT
)

copy_images(
    os.path.join(CATARACT_PATH, "test/normal"),
    f"{BASE_DST}/val/normal",
    VAL_LIMIT
)

print("✅ Dataset prepared successfully")