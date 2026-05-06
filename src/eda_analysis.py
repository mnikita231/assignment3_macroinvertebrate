"""
eda_analysis.py

This module contains Exploratory Data Analysis (EDA) functions for the
Assignment 3 Macroinvertebrate Image Analysis System.

Functions included:
1. Load image paths using data_loader.py.
2. Count classes and images.
3. Create a class distribution chart.
4. Create an image size summary chart.
5. Create a sample image grid.
6. Save a text summary report.

This supports Stage 1 of the assignment: Exploratory Data Analysis.
"""

import os
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
from PIL import Image

from src.data_loader import load_image_paths


# Main dataset path used by the final project.
DATASET_PATH = "data/stream_macroinvertebrates"

# Backup paths support earlier group folder names if they are accidentally used.
BACKUP_DATASET_PATHS = [
    "Data/Macroinvertebrates",
    "data/Macroinvertebrates",
    "Data/stream_macroinvertebrates",
]

# Folder where charts and reports are saved.
OUTPUT_PATH = "outputs"


def get_dataset_path():
    """
    Find the dataset folder.

    Returns:
        str: A valid dataset folder path.

    Raises:
        FileNotFoundError: If no valid dataset folder exists.
    """
    possible_paths = [DATASET_PATH] + BACKUP_DATASET_PATHS

    for path in possible_paths:
        if os.path.exists(path):
            return path

    raise FileNotFoundError(
        "Dataset folder was not found. Please save the dataset in: "
        "data/stream_macroinvertebrates"
    )


def get_image_data():
    """
    Load image paths from the dataset.

    Returns:
        dict: key = class name, value = list of image file paths.
    """
    dataset_path = get_dataset_path()
    return load_image_paths(dataset_path)


def get_class_counts():
    """
    Count the number of image files in each class folder.

    Returns:
        dict: key = class name, value = image count.
    """
    image_data = get_image_data()
    return {class_name: len(image_paths) for class_name, image_paths in image_data.items()}


def build_dataset_summary():
    """
    Build a readable text summary of the dataset.

    Returns:
        str: Dataset summary text.
    """
    dataset_path = get_dataset_path()
    class_counts = get_class_counts()

    total_classes = len(class_counts)
    total_images = sum(class_counts.values())

    summary_lines = [
        "Macroinvertebrate Dataset Summary",
        "----------------------------------",
        f"Dataset path: {dataset_path}",
        f"Total classes: {total_classes}",
        f"Total images: {total_images}",
        "",
        "Images per class:"
    ]

    for class_name, count in class_counts.items():
        summary_lines.append(f"{class_name}: {count} images")

    if class_counts:
        largest_class = max(class_counts, key=class_counts.get)
        smallest_class = min(class_counts, key=class_counts.get)

        summary_lines.extend([
            "",
            "Basic EDA observation:",
            f"The largest class is {largest_class} with {class_counts[largest_class]} images.",
            f"The smallest class is {smallest_class} with {class_counts[smallest_class]} images.",
            "This shows that the dataset is imbalanced, which is important for analysis."
        ])

    return "\n".join(summary_lines)


def print_dataset_summary():
    """
    Print the dataset summary to the terminal.
    """
    print(build_dataset_summary())


def create_class_distribution_chart():
    """
    Create and save a bar chart showing the number of images per class.

    Returns:
        str: Path to the saved chart.
    """
    class_counts = get_class_counts()
    os.makedirs(OUTPUT_PATH, exist_ok=True)

    # Sort class names alphabetically so the chart is consistent and readable.
    sorted_counts = dict(sorted(class_counts.items()))
    class_names = list(sorted_counts.keys())
    counts = list(sorted_counts.values())

    plt.figure(figsize=(12, 6))
    plt.bar(class_names, counts)
    plt.xlabel("Macroinvertebrate Class")
    plt.ylabel("Number of Images")
    plt.title("Class Distribution of Macroinvertebrate Images")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    output_file = os.path.join(OUTPUT_PATH, "class_distribution.png")
    plt.savefig(output_file, dpi=150)
    plt.show()

    return output_file


def create_image_size_summary_chart():
    """
    Create and save histograms showing image width and height distributions.

    This analysis checks whether image dimensions are consistent across the
    dataset.

    Returns:
        str: Path to the saved image size summary chart.
    """
    image_data = get_image_data()
    os.makedirs(OUTPUT_PATH, exist_ok=True)

    widths = []
    heights = []

    for image_paths in image_data.values():
        for image_path in image_paths:
            try:
                with Image.open(image_path) as image:
                    width, height = image.size
                    widths.append(width)
                    heights.append(height)
            except Exception:
                # Skip unreadable image files without stopping the program.
                continue

    if not widths or not heights:
        raise FileNotFoundError("No valid image sizes could be read.")

    plt.figure(figsize=(12, 5))

    plt.subplot(1, 2, 1)
    plt.hist(widths, bins=20)
    plt.title("Image Width Distribution")
    plt.xlabel("Width (pixels)")
    plt.ylabel("Frequency")

    plt.subplot(1, 2, 2)
    plt.hist(heights, bins=20)
    plt.title("Image Height Distribution")
    plt.xlabel("Height (pixels)")
    plt.ylabel("Frequency")

    plt.tight_layout()

    output_file = os.path.join(OUTPUT_PATH, "image_size_summary.png")
    plt.savefig(output_file, dpi=150)
    plt.show()

    return output_file


def create_sample_images_grid(max_images=16):
    """
    Create and save a grid of sample images from the dataset.

    Args:
        max_images (int): Maximum number of sample images to display.

    Returns:
        str: Path to the saved sample image grid.
    """
    image_data = get_image_data()
    os.makedirs(OUTPUT_PATH, exist_ok=True)

    sample_images = []

    for class_name, image_paths in image_data.items():
        if image_paths:
            sample_images.append((class_name, image_paths[0]))

        if len(sample_images) >= max_images:
            break

    if not sample_images:
        raise FileNotFoundError("No image files were found in the dataset.")

    columns = 4
    rows = (len(sample_images) + columns - 1) // columns

    plt.figure(figsize=(12, 10))

    for index, (class_name, image_path) in enumerate(sample_images):
        image = mpimg.imread(image_path)

        plt.subplot(rows, columns, index + 1)
        plt.imshow(image)
        plt.title(class_name, fontsize=9)
        plt.axis("off")

    plt.suptitle("Sample Macroinvertebrate Images", fontsize=14)
    plt.tight_layout(rect=[0, 0, 1, 0.96])

    output_file = os.path.join(OUTPUT_PATH, "sample_images.png")
    plt.savefig(output_file, dpi=150)
    plt.show()

    return output_file


def save_summary_report():
    """
    Save the dataset summary as a text report.

    Returns:
        str: Path to the saved report.
    """
    os.makedirs(OUTPUT_PATH, exist_ok=True)

    summary_text = build_dataset_summary()
    output_file = os.path.join(OUTPUT_PATH, "dataset_summary_report.txt")

    with open(output_file, "w", encoding="utf-8") as report_file:
        report_file.write(summary_text)

    return output_file


if __name__ == "__main__":
    print_dataset_summary()
    create_class_distribution_chart()
    create_image_size_summary_chart()
    create_sample_images_grid()
    save_summary_report()
