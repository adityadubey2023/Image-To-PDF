#!/usr/bin/env python3
"""
Test script to verify the image to PDF conversion logic.
Run this before building the macOS app to ensure everything works.
"""

import os
import sys
import tempfile
import time
from PIL import Image

# Add the current directory to path so we can import from our main script
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def create_test_images(folder_path, num_images=3):
    """Create test images with different creation times."""
    print(f"Creating {num_images} test images in {folder_path}...")
    
    images = []
    for i in range(num_images):
        # Create a simple colored image
        img = Image.new('RGB', (800, 600), color=(i * 50, 100 + i * 50, 150 + i * 50))
        
        # Save the image
        filename = f"test_image_{i}.png"
        filepath = os.path.join(folder_path, filename)
        img.save(filepath)
        images.append(filepath)
        print(f"  Created {filename}")
        
        # Small delay to ensure different creation times
        time.sleep(0.1)
    
    return images

def test_image_sorting(folder_path):
    """Test that images are sorted by creation time."""
    print("\nTesting image sorting...")
    
    # Import the converter class
    from image_to_pdf_gui import ImageToPDFConverter
    
    # Create a mock root window (hidden)
    import tkinter as tk
    root = tk.Tk()
    root.withdraw()  # Hide the window
    
    converter = ImageToPDFConverter(root)
    
    # Test the get_image_files method
    image_files = converter.get_image_files(folder_path)
    
    if not image_files:
        print("ERROR: No images found!")
        root.destroy()
        return False
    
    print(f"Found {len(image_files)} images:")
    for filepath, creation_time in image_files:
        filename = os.path.basename(filepath)
        print(f"  {filename} - Created: {time.ctime(creation_time)}")
    
    # Verify they are sorted by creation time
    creation_times = [ct for _, ct in image_files]
    is_sorted = all(creation_times[i] <= creation_times[i+1] for i in range(len(creation_times)-1))
    
    if is_sorted:
        print("✓ Images are correctly sorted by creation time")
    else:
        print("✗ Images are NOT sorted correctly!")
    
    root.destroy()
    return is_sorted

def test_pdf_conversion(folder_path):
    """Test PDF conversion."""
    print("\nTesting PDF conversion...")
    
    # Import the converter
    from image_to_pdf_gui import ImageToPDFConverter
    
    import tkinter as tk
    root = tk.Tk()
    root.withdraw()
    
    converter = ImageToPDFConverter(root)
    
    # Set the folder path
    converter.selected_folder.set(folder_path)
    converter.output_file.set("test_output.pdf")
    
    # Run conversion
    converter.convert_images_to_pdf()
    
    # Check if PDF was created
    pdf_path = os.path.join(folder_path, "test_output.pdf")
    
    # Wait a bit for the conversion to complete
    time.sleep(2)
    
    if os.path.exists(pdf_path):
        file_size = os.path.getsize(pdf_path)
        print(f"✓ PDF created successfully: {pdf_path}")
        print(f"  File size: {file_size / 1024:.2f} KB")
        root.destroy()
        return True
    else:
        print(f"✗ PDF was not created at {pdf_path}")
        root.destroy()
        return False

def cleanup_test_files(folder_path):
    """Clean up test files."""
    print("\nCleaning up test files...")
    
    files_to_remove = []
    for filename in os.listdir(folder_path):
        if filename.startswith("test_"):
            filepath = os.path.join(folder_path, filename)
            files_to_remove.append(filepath)
            try:
                os.remove(filepath)
                print(f"  Removed: {filename}")
            except OSError as e:
                print(f"  Could not remove {filename}: {e}")
    
    return len(files_to_remove)

def main():
    """Run all tests."""
    print("=" * 60)
    print("Image to PDF Converter - Test Suite")
    print("=" * 60)
    
    # Create a temporary folder for testing
    temp_folder = tempfile.mkdtemp(prefix="image_to_pdf_test_")
    print(f"Test folder: {temp_folder}")
    
    try:
        # Create test images
        create_test_images(temp_folder, 3)
        
        # Test sorting
        sorting_ok = test_image_sorting(temp_folder)
        
        # Test PDF conversion
        conversion_ok = test_pdf_conversion(temp_folder)
        
        # Summary
        print("\n" + "=" * 60)
        print("Test Summary")
        print("=" * 60)
        print(f"Image Sorting Test: {'PASSED' if sorting_ok else 'FAILED'}")
        print(f"PDF Conversion Test: {'PASSED' if conversion_ok else 'FAILED'}")
        
        if sorting_ok and conversion_ok:
            print("\n✓ All tests passed! The application is working correctly.")
            print("You can now build the macOS app bundle.")
            return 0
        else:
            print("\n✗ Some tests failed. Please check the errors above.")
            return 1
            
    finally:
        # Cleanup
        cleanup_test_files(temp_folder)
        try:
            os.rmdir(temp_folder)
            print(f"\nRemoved temporary test folder: {temp_folder}")
        except OSError:
            pass

if __name__ == "__main__":
    sys.exit(main())

