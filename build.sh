#!/bin/bash

# Build script for AI_Aware using PyInstaller

echo "🔨 Building AI_Aware with PyInstaller..."

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "⚠️  Virtual environment not found. Running setup.sh first..."
    ./setup.sh
fi

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source .venv/bin/activate

# Clean previous builds
echo "🧹 Cleaning previous builds..."
rm -rf build dist

# Run PyInstaller
echo "📦 Running PyInstaller..."
pyinstaller AI_Aware.spec

# Check if build was successful
if [ -f "dist/AI_Aware" ]; then
    # Copy data folder to dist
    echo "📋 Copying data folder to dist..."
    cp -r data dist/
    
    echo "✅ Build successful!"
    echo "📍 Executable location: dist/AI_Aware"
    echo "📍 Data folder location: dist/data/"
    echo ""
    echo "⚠️  IMPORTANT: When distributing, include BOTH:"
    echo "   - dist/AI_Aware (executable)"
    echo "   - dist/data/ (data folder)"
    echo ""
    echo "To run the application:"
    echo "  cd dist && ./AI_Aware"
else
    echo "❌ Build failed!"
    exit 1
fi

