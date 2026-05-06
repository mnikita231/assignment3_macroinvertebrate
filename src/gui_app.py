"""
gui_app.py

This module creates the Tkinter Graphical User Interface (GUI) for the
Assignment 3 Macroinvertebrate Image Analysis System.

The GUI allows the user to:
1. View a dataset summary.
2. Generate a class distribution chart.
3. Generate an image size summary chart.
4. Generate a sample image grid.
5. Save a summary report.
6. Exit the program.

This supports Stage 3 of the assignment: GUI Deployment.
"""

import tkinter as tk
from tkinter import messagebox

from src.eda_analysis import (
    build_dataset_summary,
    create_class_distribution_chart,
    create_image_size_summary_chart,
    create_sample_images_grid,
    save_summary_report,
)


def show_dataset_summary():
    """
    Display the dataset summary in a pop-up message box.
    """
    try:
        summary_text = build_dataset_summary()
        messagebox.showinfo("Dataset Summary", summary_text)
    except FileNotFoundError:
        messagebox.showerror(
            "Dataset Error",
            "Dataset folder was not found. Please save the dataset in:\n"
            "data/stream_macroinvertebrates"
        )


def show_class_distribution_chart():
    """
    Generate and display the class distribution chart.
    """
    try:
        output_file = create_class_distribution_chart()
        messagebox.showinfo("Chart Created", f"Chart saved to:\n{output_file}")
    except FileNotFoundError:
        messagebox.showerror(
            "Dataset Error",
            "Dataset folder was not found. Please check the dataset folder."
        )


def show_image_size_summary():
    """
    Generate and display the image size summary chart.
    """
    try:
        output_file = create_image_size_summary_chart()
        messagebox.showinfo("Image Size Summary Created", f"Chart saved to:\n{output_file}")
    except FileNotFoundError:
        messagebox.showerror(
            "Dataset Error",
            "No valid image sizes were found. Please check the dataset folder."
        )


def show_sample_images():
    """
    Generate and display a sample image grid.
    """
    try:
        output_file = create_sample_images_grid()
        messagebox.showinfo("Sample Images Created", f"Sample images saved to:\n{output_file}")
    except FileNotFoundError:
        messagebox.showerror(
            "Dataset Error",
            "No dataset images were found. Please check the dataset folder."
        )


def save_report():
    """
    Save the dataset summary report.
    """
    try:
        output_file = save_summary_report()
        messagebox.showinfo("Report Saved", f"Report saved to:\n{output_file}")
    except FileNotFoundError:
        messagebox.showerror(
            "Dataset Error",
            "Dataset folder was not found. Please check the dataset folder."
        )


def show_about():
    """
    Display project information.
    """
    messagebox.showinfo(
        "About",
        "Macroinvertebrate Image Analysis System\n\n"
        "Software Technology Assignment 3\n"
        "Stage 1: Exploratory Data Analysis\n"
        "Stage 3: GUI Deployment\n\n"
        "This system analyses a macroinvertebrate image dataset by producing "
        "summary statistics, charts, sample image displays, and a text report."
    )


def create_button(parent, text, command):
    """
    Create a standard GUI button.
    """
    button = tk.Button(
        parent,
        text=text,
        width=36,
        height=2,
        command=command
    )
    button.pack(pady=7)
    return button


def run_app():
    """
    Create and run the main Tkinter application window.
    """
    root = tk.Tk()
    root.title("Macroinvertebrate Image Analysis System")
    root.geometry("820x650")
    root.resizable(False, False)

    title_label = tk.Label(
        root,
        text="Macroinvertebrate Image Analysis System",
        font=("Arial", 20, "bold")
    )
    title_label.pack(pady=20)

    description_label = tk.Label(
        root,
        text="Assignment 3 - Exploratory Data Analysis and GUI Application",
        font=("Arial", 12)
    )
    description_label.pack(pady=5)

    instruction_label = tk.Label(
        root,
        text="Use the buttons below to analyse the macroinvertebrate image dataset.",
        font=("Arial", 10)
    )
    instruction_label.pack(pady=5)

    button_frame = tk.Frame(root)
    button_frame.pack(pady=18)

    create_button(button_frame, "Show Dataset Summary", show_dataset_summary)
    create_button(button_frame, "Create Class Distribution Chart", show_class_distribution_chart)
    create_button(button_frame, "Create Image Size Summary", show_image_size_summary)
    create_button(button_frame, "Show Sample Images", show_sample_images)
    create_button(button_frame, "Save Summary Report", save_report)
    create_button(button_frame, "About Project", show_about)
    create_button(button_frame, "Exit", root.destroy)

    footer_label = tk.Label(
        root,
        text="Group Project | Python Tkinter GUI | Exploratory Data Analysis",
        font=("Arial", 10)
    )
    footer_label.pack(side="bottom", pady=15)

    root.mainloop()
