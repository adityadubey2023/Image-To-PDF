"""
Setup script for creating macOS application bundle.
Install py2app first: pip install py2app

Usage:
    python setup.py py2app
    
This will create a dist/ folder containing the ImageToPDFConverter.app
"""

from setuptools import setup

APP = ['image_to_pdf_gui.py']
DATA_FILES = []
OPTIONS = {
    'argv_emulation': True,
}

setup(
    app=APP,
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
)

