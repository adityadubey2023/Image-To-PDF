#!/usr/bin/env python3
"""
Image to PDF Converter GUI for macOS
Allows users to select a folder and convert all images to a single PDF file.
Images are sorted by creation time (oldest first).
All images are resized to a consistent landscape size with no margins.
"""

import os
import sys
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image
import time
import threading


class ImageToPDFConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Image to PDF Converter")
        self.root.geometry("500x350")
        self.root.resizable(False, False)
        
        # Set window icon (optional, will use default if not available)
        self.root.configure(bg="#f0f0f0")
        
        # Variables
        self.selected_folder = tk.StringVar()
        self.output_file = tk.StringVar()
        self.status_var = tk.StringVar(value="Ready")
        self.progress_var = tk.DoubleVar()
        self.is_processing = False
        
        # Create GUI elements
        self.create_widgets()
        
        # Center window on screen
        self.center_window()
    
    def center_window(self):
        """Center the window on the screen."""
        self.root.update_idletasks()
        width = 500
        height = 350
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f"{width}x{height}+{x}+{y}")
    
    def create_widgets(self):
        """Create all GUI widgets."""
        # Main frame
        main_frame = tk.Frame(self.root, bg="#f0f0f0", padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title label
        title_label = tk.Label(
            main_frame, 
            text="Image to PDF Converter",
            font=("Arial", 18, "bold"),
            bg="#f0f0f0",
            fg="#333"
        )
        title_label.pack(pady=(0, 15))
        
        # Subtitle for info
        subtitle_label = tk.Label(
            main_frame,
            text="All images resized to match first image size, landscape, no margins",
            font=("Arial", 9),
            bg="#f0f0f0",
            fg="#666"
        )
        subtitle_label.pack(pady=(0, 15))
        
        # Folder selection frame
        folder_frame = tk.Frame(main_frame, bg="#f0f0f0")
        folder_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(
            folder_frame,
            text="Select Folder:",
            font=("Arial", 11),
            bg="#f0f0f0",
            fg="#333"
        ).pack(side=tk.LEFT)
        
        folder_entry = tk.Entry(
            folder_frame,
            textvariable=self.selected_folder,
            font=("Arial", 10),
            width=30,
            state="readonly"
        )
        folder_entry.pack(side=tk.LEFT, padx=(10, 5))
        
        browse_button = tk.Button(
            folder_frame,
            text="Browse",
            font=("Arial", 10),
            command=self.browse_folder,
            bg="#007AFF",
            fg="white",
            relief=tk.FLAT,
            padx=15,
            pady=5
        )
        browse_button.pack(side=tk.LEFT)
        
        # Output filename frame
        output_frame = tk.Frame(main_frame, bg="#f0f0f0")
        output_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(
            output_frame,
            text="Output PDF:",
            font=("Arial", 11),
            bg="#f0f0f0",
            fg="#333"
        ).pack(side=tk.LEFT)
        
        output_entry = tk.Entry(
            output_frame,
            textvariable=self.output_file,
            font=("Arial", 10),
            width=30
        )
        output_entry.pack(side=tk.LEFT, padx=(10, 5))
        output_entry.insert(0, "output.pdf")
        
        # Convert button
        convert_button = tk.Button(
            main_frame,
            text="Convert to PDF",
            font=("Arial", 12, "bold"),
            command=self.start_conversion,
            bg="#34C759",
            fg="white",
            relief=tk.FLAT,
            padx=30,
            pady=10
        )
        convert_button.pack(pady=20)
        
        # Progress bar
        self.progress_bar = ttk.Progressbar(
            main_frame,
            variable=self.progress_var,
            maximum=100,
            length=400
        )
        self.progress_bar.pack(pady=10)
        
        # Status label
        status_label = tk.Label(
            main_frame,
            textvariable=self.status_var,
            font=("Arial", 10),
            bg="#f0f0f0",
            fg="#666"
        )
        status_label.pack(pady=5)
    
    def browse_folder(self):
        """Open folder selection dialog."""
        folder_selected = filedialog.askdirectory(
            title="Select Folder with Images",
            mustexist=True
        )
        
        if folder_selected:
            self.selected_folder.set(folder_selected)
            # Set default output filename based on folder name
            folder_name = os.path.basename(folder_selected)
            default_output = f"{folder_name}.pdf"
            self.output_file.set(default_output)
            self.status_var.set(f"Selected: {folder_selected}")
    
    def get_image_files(self, folder_path):
        """
        Get all image files from folder and sort by creation time.
        Returns list of (filepath, creation_time) tuples.
        """
        # Supported image extensions
        image_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.tif', '.webp'}
        
        image_files = []
        
        for filename in os.listdir(folder_path):
            if any(filename.lower().endswith(ext) for ext in image_extensions):
                filepath = os.path.join(folder_path, filename)
                try:
                    # Get creation time on macOS
                    stat_info = os.stat(filepath)
                    creation_time = getattr(stat_info, 'st_birthtime', stat_info.st_mtime)
                    image_files.append((filepath, creation_time))
                except (OSError, AttributeError):
                    try:
                        stat_info = os.stat(filepath)
                        creation_time = stat_info.st_mtime
                        image_files.append((filepath, creation_time))
                    except OSError:
                        continue
        
        # Sort by creation time (oldest first)
        image_files.sort(key=lambda x: x[1])
        
        return image_files
    
    def resize_image_to_target(self, img, target_width, target_height):
        """
        Resize image to fit within target dimensions while maintaining aspect ratio.
        Pads with black if necessary to maintain exact dimensions.
        """
        # Get original dimensions
        img_width, img_height = img.size
        target_ratio = target_width / target_height
        img_ratio = img_width / img_height
        
        if img_ratio > target_ratio:
            # Image is wider - scale by width
            new_width = target_width
            new_height = int(img_height * (target_width / img_width))
        else:
            # Image is taller - scale by height
            new_height = target_height
            new_width = int(img_width * (target_height / img_height))
        
        # Resize image
        resized_img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
        
        # Create new image with target size and fill with black
        result_img = Image.new('RGB', (target_width, target_height), (0, 0, 0))
        
        # Paste resized image in center
        left = (target_width - new_width) // 2
        top = (target_height - new_height) // 2
        result_img.paste(resized_img, (left, top))
        
        return result_img
    
    def convert_images_to_pdf(self):
        """Convert images to PDF in a separate thread."""
        folder_path = self.selected_folder.get()
        output_filename = self.output_file.get()
        
        if not folder_path:
            self.status_var.set("Error: Please select a folder first")
            messagebox.showerror("Error", "Please select a folder containing images.")
            self.is_processing = False
            return
        
        if not os.path.exists(folder_path):
            self.status_var.set("Error: Folder does not exist")
            messagebox.showerror("Error", "The selected folder does not exist.")
            self.is_processing = False
            return
        
        # Get and sort image files
        self.status_var.set("Scanning for images...")
        image_files = self.get_image_files(folder_path)
        
        if not image_files:
            self.status_var.set("Error: No images found in folder")
            messagebox.showerror("Error", "No image files found in the selected folder.")
            self.is_processing = False
            return
        
        # Create output path
        output_path = os.path.join(folder_path, output_filename)
        
        try:
            self.status_var.set(f"Processing {len(image_files)} images...")
            
            # First pass: Get dimensions from first image (for landscape base)
            first_img = Image.open(image_files[0][0])
            first_img = first_img.convert('RGB')
            
            # Ensure landscape orientation - swap width/height if portrait
            base_width, base_height = first_img.size
            if base_height > base_width:
                base_width, base_height = base_height, base_width
            
            target_width = base_width
            target_height = base_height
            
            self.status_var.set(f"Using size: {target_width}x{target_height} pixels")
            
            images = []
            
            for i, (filepath, creation_time) in enumerate(image_files):
                # Update progress
                progress = (i / len(image_files)) * 100
                self.progress_var.set(progress)
                
                # Open and process image
                img = Image.open(filepath)
                
                # Convert to RGB if necessary (PDF requires RGB)
                if img.mode in ('RGBA', 'P'):
                    img = img.convert('RGB')
                elif img.mode != 'RGB':
                    img = img.convert('RGB')
                
                # Resize to target dimensions (fit, no crop, pad with black)
                processed_img = self.resize_image_to_target(img, target_width, target_height)
                images.append(processed_img)
                
                # Update status
                filename = os.path.basename(filepath)
                self.status_var.set(f"Processing: {filename}")
            
            # Save as PDF
            self.status_var.set("Saving PDF...")
            if images:
                # Save PDF at the target dimensions (300 DPI equivalent)
                images[0].save(
                    output_path,
                    save_all=True,
                    append_images=images[1:],
                    dpi=(300, 300)
                )
            
            self.progress_var.set(100)
            self.status_var.set(f"Success! PDF saved to: {output_path}")
            messagebox.showinfo("Success", 
                            f"PDF created successfully!\n\n"
                            f"Output: {output_path}\n\n"
                            f"Page size: {target_width}x{target_height} pixels (landscape)\n"
                            f"All images resized to consistent size with no margins.")
            
        except Exception as e:
            self.status_var.set(f"Error: {str(e)}")
            messagebox.showerror("Error", f"Failed to create PDF:\n{str(e)}")
        
        finally:
            self.is_processing = False
            # Reset progress after a short delay
            self.root.after(2000, lambda: self.progress_var.set(0))
            self.root.after(2000, lambda: self.status_var.set("Ready"))
    
    def start_conversion(self):
        """Start the conversion process in a separate thread."""
        if self.is_processing:
            messagebox.showwarning("Warning", "Conversion already in progress.")
            return
        
        self.is_processing = True
        self.progress_var.set(0)
        
        # Run conversion in separate thread to keep GUI responsive
        thread = threading.Thread(target=self.convert_images_to_pdf)
        thread.daemon = True
        thread.start()


def main():
    """Main entry point for the application."""
    root = tk.Tk()
    
    app = ImageToPDFConverter(root)
    
    # Handle window close event
    def on_closing():
        if app.is_processing:
            if messagebox.askokcancel("Quit", "Conversion in progress. Are you sure you want to quit?"):
                root.destroy()
        else:
            root.destroy()
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    
    # Start the application
    root.mainloop()


if __name__ == "__main__":
    main()
