# -*- mode: python ; coding: utf-8 -*-
"""
PyInstaller spec file for Image to PDF Converter
"""

block_cipher = None

a = Analysis(
    ['image_to_pdf_gui.py'],
    pathex=[],
    binaries=[],
    datas=[],
    hiddenimports=['PIL._imaging', 'PIL._imagingcms', 'PIL._imagingmath', 'PIL._imagingtk', 
                   'tkinter', 'tkinter.filedialog', 'tkinter.messagebox', 'tkinter.simpledialog'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='ImageToPDFConverter',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,  # Set to False to hide console
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='ImageToPDFConverter',
)

