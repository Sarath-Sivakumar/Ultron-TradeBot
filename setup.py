from distutils.core import setup
# IntComms RAIDER
setup(
    name='YourPackageName',
    version='1.0',
    py_modules=['Launcher.py'],
    entry_points={
        'console_scripts': [
            'Launcher = Launcher:main',
        ],
    },
    options={
        'py2exe': {
            'bundle_files': 1,
            'compressed': True,
            'optimize': 2,
            'includes': ['src'],  # Include any additional modules if needed
            'dll_excludes': ['MSVCP90.dll'],  # Exclude unnecessary DLLs
            'icon': 'src\icons\Raider.png',  # Set the path to your icon file
        }
    },
    zipfile=None,
)