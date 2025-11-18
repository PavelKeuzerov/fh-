# -*- mode: python ; coding: utf-8 -*-
import os
from PyInstaller.utils.hooks import collect_data_files

block_cipher = None

# собираем кэш Playwright
playwright_cache = os.path.expanduser('~/Library/Caches/ms-playwright')
datas = collect_data_files(playwright_cache, subdir='playwright')

a = Analysis(
    ['run_quiz.py'],
    pathex=[os.path.abspath('.')],
    binaries=[],
    datas=datas,
    hiddenimports=[],
    hookspath=[],
    runtime_hooks=[],
    excludes=[],
    cipher=block_cipher
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='run_quiz',   # Имя исполняемого файла
    debug=False,
    strip=False,
    upx=True,
    console=True,       # True — если нужна консоль
    onefile=True        # Собираем всё в один файл
)
