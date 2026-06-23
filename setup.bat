@echo off
REM 3D STL Optimizer - Windows Quick Start
REM This script sets up and tests the implementation

echo.
echo ========================================================================
echo   3D STL Optimizer - Windows Setup & Test
echo ========================================================================
echo.

REM Check Python installation
echo [1/5] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)
python --version
echo OK - Python found
echo.

REM Check NumPy
echo [2/5] Checking NumPy installation...
python -c "import numpy" >nul 2>&1
if errorlevel 1 (
    echo Installing NumPy...
    python -m pip install numpy
) else (
    echo OK - NumPy already installed
)
echo.

REM Run tests
echo [3/5] Running tests...
python test_implementation.py
echo.

REM Create shortcut info
echo [4/5] Web Application Setup
echo.
echo To use the 3D STL Optimizer Web App:
echo.
echo 1. Open stl_optimizer.html in your web browser
echo    (Double-click the file or drag it to your browser)
echo.
echo 2. Drag your STL file onto the web app
echo.
echo 3. Adjust quality parameters
echo.
echo 4. Click "Process"
echo.
echo 5. Click "Download" to save your optimized model
echo.

REM Run example
echo [5/5] Ready to use!
echo.
echo Next steps:
echo.
echo  Option A - Web App (Easiest):
echo    1. Double-click "stl_optimizer.html"
echo.
echo  Option B - Python Backend:
echo    1. Open Command Prompt in this directory
echo    2. Run: python example_usage.py
echo.
echo  Option C - Write Your Own Script:
echo    1. Create a Python file with:
echo.
echo       from mesh_scanner import Mesh3DScanner, ProcessingParameters
echo.
echo       scanner = Mesh3DScanner()
echo       scanner.load_file("your_model.obj")
echo       params = ProcessingParameters()
echo       scanner.process(params)
echo       scanner.save("optimized.stl")
echo.
echo ========================================================================
echo Documentation:
echo ========================================================================
echo  • README.md - Overview and quick start
echo  • 3D_SCANNING_PROMPT.md - System instructions
echo  • WEB_APP_DOCUMENTATION.md - Web app detailed guide
echo  • CONFIGURATION_GUIDE.md - Setup and parameters
echo  • DESIGN_SPECIFICATION.md - Technical architecture
echo ========================================================================
echo.

pause
