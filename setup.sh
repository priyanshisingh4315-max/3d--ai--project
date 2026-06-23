#!/bin/bash
# 3D STL Optimizer - Unix/Linux/Mac Quick Start
# This script sets up and tests the implementation

echo ""
echo "========================================================================"
echo "  3D STL Optimizer - Setup & Test"
echo "========================================================================"
echo ""

# Check Python installation
echo "[1/5] Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.8+ using:"
    echo "  macOS:  brew install python3"
    echo "  Linux:  sudo apt-get install python3"
    exit 1
fi
python3 --version
echo "OK - Python found"
echo ""

# Check NumPy
echo "[2/5] Checking NumPy installation..."
if ! python3 -c "import numpy" 2>/dev/null; then
    echo "Installing NumPy..."
    python3 -m pip install numpy
else
    echo "OK - NumPy already installed"
fi
echo ""

# Run tests
echo "[3/5] Running tests..."
python3 test_implementation.py
echo ""

# Web app setup
echo "[4/5] Web Application Setup"
echo ""
echo "To use the 3D STL Optimizer Web App:"
echo ""
echo "1. Open stl_optimizer.html in your web browser"
echo "   macOS:  open stl_optimizer.html"
echo "   Linux:  xdg-open stl_optimizer.html"
echo ""
echo "2. Drag your STL file onto the web app"
echo ""
echo "3. Adjust quality parameters"
echo ""
echo "4. Click \"Process\""
echo ""
echo "5. Click \"Download\" to save your optimized model"
echo ""

# Final instructions
echo "[5/5] Ready to use!"
echo ""
echo "Next steps:"
echo ""
echo "  Option A - Web App (Easiest):"
echo "    1. open stl_optimizer.html  (macOS)"
echo "    2. xdg-open stl_optimizer.html  (Linux)"
echo ""
echo "  Option B - Python Backend:"
echo "    1. python3 example_usage.py"
echo ""
echo "  Option C - Write Your Own Script:"
echo "    1. Create a Python file with:"
echo ""
echo "       from mesh_scanner import Mesh3DScanner, ProcessingParameters"
echo ""
echo "       scanner = Mesh3DScanner()"
echo "       scanner.load_file('your_model.obj')"
echo "       params = ProcessingParameters()"
echo "       scanner.process(params)"
echo "       scanner.save('optimized.stl')"
echo ""
echo "========================================================================"
echo "Documentation:"
echo "========================================================================"
echo "  • README.md - Overview and quick start"
echo "  • 3D_SCANNING_PROMPT.md - System instructions"
echo "  • WEB_APP_DOCUMENTATION.md - Web app detailed guide"
echo "  • CONFIGURATION_GUIDE.md - Setup and parameters"
echo "  • DESIGN_SPECIFICATION.md - Technical architecture"
echo "========================================================================"
echo ""
