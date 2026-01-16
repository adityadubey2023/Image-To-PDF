#!/bin/bash
# Image to PDF Converter Launcher
# Double-click this file or run from terminal to launch the app

# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd"

# Change to the script directory
cd "$SCRIPT_DIR"

# Run the ImageToPDFConverter application
if [ -d "ImageToPDFConverter" ]; then
    ./ImageToPDFConverter/ImageToPDFConverter
else
    echo "Error: ImageToPDFConverter directory not found!"
    echo "Please make sure you're running this script from the 'dist' folder."
    echo "Current directory: $SCRIPT_DIR"
    echo "Contents: $(ls -la)"
    read -p "Press Enter to continue..."
fi

