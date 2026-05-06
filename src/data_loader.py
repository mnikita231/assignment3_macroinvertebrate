"""
data_loader.py

This module loads image file paths from the macroinvertebrate dataset.

Keeping dataset loading in a separate module makes the project easier to
read, test, and maintain.
"""

import os


IMAGE_EXTENSIONS = (".jpg", ".jpeg", ".png")


def load_image_paths(data_dir):
    """
    Load image file paths from a dataset organised into class folders.

    Expected structure:
        data/stream_macroinvertebrates/
            Asellus sp/
            Baetidae sp/
            Gammarus sp/
            ...

    Args:
        data_dir (str): Path to the dataset folder.

    Returns:
        dict: key = class name, value = list of image file paths.

    Raises:
        FileNotFoundError: If the dataset folder does not exist.
    """
    image_data = {}

    if not os.path.exists(data_dir):
        raise FileNotFoundError(f"Dataset folder not found: {data_dir}")

    for class_name in sorted(os.listdir(data_dir)):
        class_path = os.path.join(data_dir, class_name)

        if os.path.isdir(class_path):
            image_paths = []

            for file_name in sorted(os.listdir(class_path)):
                if file_name.lower().endswith(IMAGE_EXTENSIONS):
                    image_paths.append(os.path.join(class_path, file_name))

            image_data[class_name] = image_paths

    return image_data
