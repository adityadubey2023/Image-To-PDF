# Image to PDF Converter for macOS

A simple, user-friendly GUI application that converts image folders into a single PDF file. Images are automatically sorted by their creation time, ensuring the oldest images appear first in the PDF.

## Features

- 📁 **Easy Folder Selection**: Browse and select folders containing images
- 🖼️ **Multiple Format Support**: Supports JPG, PNG, GIF, BMP, TIFF, and WebP
- 📅 **Smart Sorting**: Automatically sorts images by creation time (oldest first)
- ✅ **Progress Tracking**: Real-time progress bar during conversion
- 🎯 **Simple Interface**: Clean, intuitive macOS-style interface
- 📦 **Standalone App**: Can be run directly without Python installation

## Quick Start (No Python Required!)

The application has been pre-built using PyInstaller and is ready to use:

1. **Open the application:**
   ```bash
   # From terminal
   open dist/ImageToPDFConverter/ImageToPDFConverter
   
   # Or navigate to dist/ImageToPDFConverter/ and double-click ImageToPDFConverter
   ```

2. Select a folder containing images
3. Click "Convert to PDF"
4. Your PDF will be saved in the same folder as the images

## Requirements

- macOS 10.9 or later (tested on macOS)
- No Python or dependencies needed (already bundled)

## Installation (For Development)

### Install Dependencies

```bash
pip install Pillow
```

### Run from Source

```bash
python image_to_pdf_gui.py
```

### Build Standalone App

If you need to rebuild the standalone app:

```bash
# Install PyInstaller
pip install pyinstaller

# Build the app
pyinstaller --clean image_to_pdf_converter.spec
```

The built application will be in the `dist/ImageToPDFConverter/` folder.

## Usage

1. Launch the application
2. Click **Browse** to select a folder containing images
3. Optionally, change the output PDF filename (defaults to folder name)
4. Click **Convert to PDF**
5. Wait for the conversion to complete
6. The PDF will be saved in the same folder as the images

## How Images are Sorted

The application uses the file's creation time (on macOS, this is the `st_birthtime` attribute from the file's metadata). This ensures that:

- Images you downloaded first appear first in the PDF
- Images you created first appear first in the PDF
- The order matches what you see in Finder's "Date Created" column

## Supported Image Formats

- JPEG (.jpg, .jpeg)
- PNG (.png)
- GIF (.gif)
- BMP (.bmp)
- TIFF (.tiff, .tif)
- WebP (.webp)

## Troubleshooting

### "No images found" error
- Make sure the folder contains actual image files with supported extensions
- Check that the files aren't corrupted
- Try moving files to a new folder and selecting it again

### PDF creation failed
- Ensure you have write permissions in the selected folder
- Check that there's enough disk space
- Make sure no other application is using the output file

### Application won't start (standalone version)
- On macOS, you may need to allow the app in System Preferences > Security & Privacy
- Or run from terminal: `xattr -cr dist/ImageToPDFConverter/ImageToPDFConverter`

### Application won't start (Python version)
- Reinstall dependencies: `pip install Pillow`
- Check Python version: `python --version`
- Try running from terminal for error messages: `python image_to_pdf_gui.py`

## Development

The application is built with:
- **Tkinter**: For the graphical user interface (included with Python)
- **Pillow**: For image processing and PDF creation
- **threading**: For keeping the GUI responsive during conversion
- **PyInstaller**: For creating standalone macOS application

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to fork this project and submit pull requests for improvements or bug fixes.

