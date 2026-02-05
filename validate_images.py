import os
from PIL import Image
import shutil

BASE = os.path.join(os.path.dirname(__file__), 'dataset')
corrupt_root = os.path.join(BASE, 'corrupt')

moved = 0
checked = 0

for split in ('train','val'):
    split_dir = os.path.join(BASE, split)
    if not os.path.isdir(split_dir):
        continue
    for cls in os.listdir(split_dir):
        cls_dir = os.path.join(split_dir, cls)
        if not os.path.isdir(cls_dir):
            continue
        dest_dir = os.path.join(corrupt_root, split, cls)
        os.makedirs(dest_dir, exist_ok=True)
        for fname in os.listdir(cls_dir):
            fpath = os.path.join(cls_dir, fname)
            if not os.path.isfile(fpath):
                continue
            checked += 1
            try:
                with Image.open(fpath) as im:
                    im.verify()
                # reopen to ensure not truncated
                with Image.open(fpath) as im:
                    im.load()
            except Exception as e:
                print('Corrupt:', fpath, '->', str(e))
                shutil.move(fpath, os.path.join(dest_dir, fname))
                moved += 1

print(f'Checked {checked} images, moved {moved} corrupt files to {corrupt_root}')
