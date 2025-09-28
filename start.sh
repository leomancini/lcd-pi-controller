#!/bin/bash

# Start script for LCD display interactive mode
# This script activates the virtual environment and runs the LCD test script

echo "Starting LCD Display Interactive Mode..."
echo "========================================"

# Change to the script directory
cd "$(dirname "$0")"

# Check if virtual environment exists
if [ ! -f "bin/activate" ]; then
    echo "Error: Virtual environment not found!"
    echo "Make sure you're in the correct directory with the virtual environment."
    exit 1
fi

# Activate the virtual environment
echo "Activating virtual environment..."
source bin/activate

# Check if activation was successful
if [ $? -eq 0 ]; then
    echo "Virtual environment activated successfully!"
    
    # Test if RPLCD can be imported
    echo "Testing RPLCD import..."
    if ./bin/python -c "import RPLCD; print('RPLCD imported successfully')" 2>/dev/null; then
        echo "RPLCD module is available!"
        echo ""
        echo "Starting LCD display script..."
        echo "=============================="
        
        # Run the LCD script using the virtual environment's Python
        ./bin/python test-i2c-display.py
        
        # Deactivate virtual environment when script exits
        echo ""
        echo "Deactivating virtual environment..."
        deactivate
        echo "Session ended."
    else
        echo "Error: RPLCD module not found!"
        echo "Installing RPLCD..."
        ./bin/pip install RPLCD
        echo "RPLCD installed. Please run the script again."
        deactivate
        exit 1
    fi
else
    echo "Failed to activate virtual environment!"
    exit 1
fi