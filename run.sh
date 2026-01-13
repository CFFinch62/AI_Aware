#!/bin/bash

# Define the virtual environment directory
VENV_DIR=".venv"

# Check if the virtual environment exists
if [ ! -d "$VENV_DIR" ]; then
    echo "Virtual environment not detected. Running setup..."
    ./setup.sh
fi

# Activate the virtual environment
source "$VENV_DIR/bin/activate"

# Run the application
echo "Starting AI Account Manager..."
python main.py
