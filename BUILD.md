# Building AI_Aware

This document explains how to build AI_Aware into a standalone executable using PyInstaller.

## Prerequisites

Make sure you have all dependencies installed:

```bash
pip install -r requirements.txt
```

## Building the Application

### Quick Build

Simply run the build script:

```bash
chmod +x build.sh
./build.sh
```

### Manual Build

If you prefer to run PyInstaller manually:

```bash
pyinstaller AI_Aware.spec
```

## Build Output

After a successful build, you'll find:

- **`dist/AI_Aware`** - The standalone executable
- **`build/`** - Temporary build files (can be deleted)

## Running the Executable

```bash
./dist/AI_Aware
```

## Distribution

When distributing the application, you need to include **both**:
1. **`dist/AI_Aware`** - The executable
2. **`dist/data/`** - The data folder (contains `accounts.json`)

The executable is self-contained and includes:
- All Python dependencies
- PyQt6 libraries
- All source code from `src/`

However, the `data/` folder **must remain external** because the application needs to write to `accounts.json` when you add/edit/delete accounts or usage logs.

### Directory Structure for Distribution
```
your-app-folder/
├── AI_Aware          (executable)
└── data/
    └── accounts.json (user data)
```

Users can run the application with:
```bash
cd your-app-folder
./AI_Aware
```

## Troubleshooting

### Build Fails

1. **Missing dependencies**: Make sure all packages in `requirements.txt` are installed
2. **PyInstaller not found**: Run `pip install pyinstaller`

### Executable Won't Run

1. **Permission denied**: Run `chmod +x dist/AI_Aware`
2. **Missing data files**: The spec file should bundle the `data/` directory automatically

### Application Crashes

1. Check if `data/accounts.json` exists and is readable
2. Run with console enabled (edit `AI_Aware.spec` and set `console=True`) to see error messages

## Build Configuration

The build is configured in `AI_Aware.spec`. Key settings:

- **Single-file executable**: All dependencies bundled into one file
- **No console window**: GUI-only application (set `console=False`)
- **Data bundling**: `data/` and `src/` directories included
- **UPX compression**: Enabled to reduce file size

## Platform-Specific Notes

### Linux
- The executable is built for the current Linux distribution
- May not work on significantly different Linux versions

### Building for Other Platforms
- PyInstaller builds for the platform it runs on
- To create Windows/Mac executables, run PyInstaller on those platforms
