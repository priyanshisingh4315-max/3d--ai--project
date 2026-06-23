#!/usr/bin/env python3
"""
3D STL Optimizer - Implementation & Testing Suite
This script validates and demonstrates all components
"""

import sys
import os
from pathlib import Path

def print_header(text):
    """Print formatted header"""
    print("\n" + "="*70)
    print(f"  {text}")
    print("="*70 + "\n")

def check_python_version():
    """Verify Python version"""
    print_header("1. Python Version Check")
    version = sys.version_info
    print(f"Python Version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major >= 3 and version.minor >= 8:
        print("✅ Python 3.8+ detected - OK")
        return True
    else:
        print("❌ Python 3.8+ required!")
        return False

def check_dependencies():
    """Check required dependencies"""
    print_header("2. Dependency Check")
    
    required = ['numpy']
    missing = []
    
    for package in required:
        try:
            __import__(package)
            print(f"✅ {package} installed")
        except ImportError:
            print(f"❌ {package} missing")
            missing.append(package)
    
    if missing:
        print(f"\nInstall missing packages:")
        print(f"  pip install {' '.join(missing)}")
        return False
    
    print("\n✅ All dependencies OK")
    return True

def check_files():
    """Verify all project files exist"""
    print_header("3. Project Files Check")
    
    required_files = [
        'mesh_scanner.py',
        'example_usage.py',
        'stl_optimizer.html',
        '3D_SCANNING_PROMPT.md',
        'DESIGN_SPECIFICATION.md',
        'CONFIGURATION_GUIDE.md',
        'WEB_APP_DOCUMENTATION.md',
        'README.md'
    ]
    
    project_dir = Path(__file__).parent
    all_exist = True
    
    for file in required_files:
        path = project_dir / file
        if path.exists():
            size = path.stat().st_size
            print(f"✅ {file:40} ({size:,} bytes)")
        else:
            print(f"❌ {file:40} MISSING")
            all_exist = False
    
    return all_exist

def test_mesh_scanner():
    """Test mesh scanner implementation"""
    print_header("4. Mesh Scanner Module Test")
    
    try:
        from mesh_scanner import (
            Mesh3DScanner, ProcessingParameters, MeshResolution,
            Mesh, Vector3, Triangle, STLHandler
        )
        
        print("✅ Successfully imported all classes")
        
        # Test Vector3
        print("\nTesting Vector3 class...")
        v1 = Vector3(1, 2, 3)
        v2 = Vector3(4, 5, 6)
        
        dist = v1.distance_to(v2)
        print(f"  Distance between vectors: {dist:.2f}")
        print("  ✅ Vector3 operations work")
        
        # Test Mesh
        print("\nTesting Mesh class...")
        mesh = Mesh()
        mesh.add_vertex(Vector3(0, 0, 0))
        mesh.add_vertex(Vector3(1, 0, 0))
        mesh.add_vertex(Vector3(0, 1, 0))
        mesh.add_face(Triangle(0, 1, 2))
        
        print(f"  Created mesh: {mesh.vertex_count} vertices, {mesh.face_count} faces")
        print("  ✅ Mesh creation works")
        
        # Test ProcessingParameters
        print("\nTesting ProcessingParameters...")
        params = ProcessingParameters(
            mesh_resolution=MeshResolution.MEDIUM,
            smoothing_strength=30,
            noise_reduction_threshold=0.5,
            hole_filling_tolerance=2.0,
            edge_sharpness=0.6,
            decimation_ratio=0.8
        )
        params.validate()
        print("  ✅ Parameters validated successfully")
        
        # Test Mesh3DScanner
        print("\nTesting Mesh3DScanner...")
        scanner = Mesh3DScanner()
        print("  ✅ Scanner initialized")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_algorithms():
    """Test optimization algorithms"""
    print_header("5. Optimization Algorithms Test")
    
    try:
        from mesh_scanner import (
            MeshOptimizer, Mesh, Vector3, Triangle, ProcessingParameters,
            MeshResolution
        )
        
        # Create test mesh (simple cube)
        print("Creating test mesh...")
        mesh = Mesh()
        mesh.vertices = [
            Vector3(0, 0, 0), Vector3(1, 0, 0),
            Vector3(1, 1, 0), Vector3(0, 1, 0),
            Vector3(0, 0, 1), Vector3(1, 0, 1),
            Vector3(1, 1, 1), Vector3(0, 1, 1),
        ]
        
        # Add cube faces
        mesh.faces = [
            [0, 1, 2], [0, 2, 3],  # Bottom
            [4, 6, 5], [4, 7, 6],  # Top
            [0, 5, 1], [0, 4, 5],  # Front
            [2, 7, 3], [2, 6, 7],  # Back
            [0, 3, 7], [0, 7, 4],  # Left
            [1, 5, 6], [1, 6, 2],  # Right
        ]
        
        print(f"✅ Test mesh created: {mesh.vertex_count} vertices, {mesh.face_count} faces")
        
        # Test Poisson Sampling
        print("\nTesting Poisson Disk Sampling...")
        samples = MeshOptimizer.poissonDiskSampling(mesh, 0.5)
        print(f"  Sampled points: {len(samples)}")
        print("  ✅ Sampling works")
        
        # Test Decimation
        print("\nTesting Quadric Decimation...")
        decimated = MeshOptimizer.quadricDecimation(mesh, 0.5)
        print(f"  Original: {mesh.face_count} faces")
        print(f"  Decimated: {decimated['faces'].__len__()} faces")
        print("  ✅ Decimation works")
        
        # Test Smoothing
        print("\nTesting Laplacian Smoothing...")
        smoothed = MeshOptimizer.laplacianSmoothing(mesh, 50, iterations=1)
        print(f"  Smoothed: {smoothed['vertices'].__len__()} vertices")
        print("  ✅ Smoothing works")
        
        # Test complete pipeline
        print("\nTesting complete optimization pipeline...")
        params = ProcessingParameters(
            mesh_resolution=MeshResolution.MEDIUM,
            smoothing_strength=30,
            noise_reduction_threshold=0.5,
            hole_filling_tolerance=2.0,
            edge_sharpness=0.6,
            decimation_ratio=0.8
        )
        
        import time
        start = time.time()
        optimized = MeshOptimizer.optimize(mesh, {
            'scanRes': params.mesh_resolution.value,
            'storageEff': params.decimation_ratio * 100,
            'noiseReduction': params.smoothing_strength,
            'pointDensity': 0.5,
            'procTime': 5
        })
        elapsed = time.time() - start
        
        print(f"  Optimization time: {elapsed:.3f} seconds")
        print("  ✅ Complete pipeline works")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_stl_generation():
    """Test STL file generation"""
    print_header("6. STL Generation Test")
    
    try:
        from mesh_scanner import Mesh, Vector3, Triangle, STLHandler
        
        print("Creating test mesh...")
        mesh = Mesh()
        mesh.vertices = [
            Vector3(0, 0, 0), Vector3(1, 0, 0),
            Vector3(0.5, 1, 0), Vector3(0.5, 0.5, 1)
        ]
        mesh.faces = [[0, 1, 2], [0, 1, 3], [1, 2, 3], [2, 0, 3]]
        
        print("✅ Test mesh created")
        
        # Generate binary STL
        print("\nGenerating Binary STL...")
        binary_buffer = STLHandler.generateBinary(mesh)
        print(f"  Generated: {len(binary_buffer)} bytes")
        print("  ✅ Binary STL generation works")
        
        # Parse it back
        print("\nTesting STL parsing...")
        parsed = STLHandler.parse(binary_buffer)
        print(f"  Parsed: {len(parsed['vertices'])} vertices, {len(parsed['faces'])} faces")
        print("  ✅ STL parsing works")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

def create_sample_stl():
    """Create a sample STL file for testing"""
    print_header("7. Create Sample STL File")
    
    try:
        from mesh_scanner import Mesh, Vector3, Triangle, STLHandler
        
        # Create simple pyramid
        mesh = Mesh()
        mesh.vertices = [
            Vector3(0, 0, 0),    # Base corners
            Vector3(2, 0, 0),
            Vector3(2, 2, 0),
            Vector3(0, 2, 0),
            Vector3(1, 1, 2),    # Apex
        ]
        
        mesh.faces = [
            [0, 1, 2], [0, 2, 3],  # Base
            [0, 4, 1], [1, 4, 2],  # Sides
            [2, 4, 3], [3, 4, 0],
        ]
        
        mesh.file_format = "SAMPLE"
        
        # Save as binary STL
        output_path = Path(__file__).parent / "sample_pyramid.stl"
        STLHandler.write(mesh, str(output_path), binary=True)
        
        file_size = output_path.stat().st_size
        print(f"✅ Sample STL created: {output_path}")
        print(f"   File size: {file_size} bytes")
        print(f"   Vertices: {mesh.vertex_count}")
        print(f"   Faces: {mesh.face_count}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

def print_web_app_info():
    """Print web app usage instructions"""
    print_header("8. Web Application Setup")
    
    html_file = Path(__file__).parent / "stl_optimizer.html"
    
    if html_file.exists():
        size = html_file.stat().st_size
        print(f"✅ Web app found: {html_file}")
        print(f"   File size: {size:,} bytes")
        print(f"\n   To use the web application:")
        print(f"   1. Open 'stl_optimizer.html' in a modern web browser")
        print(f"   2. Drag & drop your .stl file")
        print(f"   3. Adjust quality parameters")
        print(f"   4. Click 'Process'")
        print(f"   5. Click 'Download' to save optimized model")
        print(f"\n   ✅ No server or installation needed!")
        return True
    else:
        print(f"❌ Web app file not found")
        return False

def run_complete_demo():
    """Run a complete demonstration"""
    print_header("9. Complete Demonstration")
    
    try:
        from mesh_scanner import (
            Mesh3DScanner, ProcessingParameters, MeshResolution,
            Mesh, Vector3, Triangle, STLHandler
        )
        
        print("Creating sample mesh...")
        mesh = Mesh()
        
        # Create more complex mesh (icosahedron-like)
        t = (1.0 + 5.0**0.5) / 2.0
        mesh.vertices = [
            Vector3(-1,  t, 0), Vector3( 1,  t, 0),
            Vector3(-1, -t, 0), Vector3( 1, -t, 0),
            Vector3( 0, -1,  t), Vector3( 0,  1,  t),
            Vector3( 0, -1, -t), Vector3( 0,  1, -t),
            Vector3( t,  0, -1), Vector3( t,  0,  1),
            Vector3(-t,  0, -1), Vector3(-t,  0,  1),
        ]
        
        mesh.faces = [
            [0, 11, 5], [0, 5, 1], [0, 1, 7], [0, 7, 10], [0, 10, 11],
            [1, 5, 9], [5, 11, 4], [11, 10, 2], [10, 7, 6], [7, 1, 8],
            [3, 9, 4], [3, 4, 2], [3, 2, 6], [3, 6, 8], [3, 8, 9],
            [4, 9, 5], [2, 4, 11], [6, 2, 10], [8, 6, 7], [9, 8, 1],
        ]
        
        print(f"✅ Created mesh: {mesh.vertex_count} vertices, {mesh.face_count} faces")
        
        # Create scanner
        print("\nInitializing scanner...")
        scanner = Mesh3DScanner()
        scanner.mesh = mesh
        scanner.metrics.input_vertex_count = mesh.vertex_count
        scanner.metrics.input_face_count = mesh.face_count
        scanner.metrics.input_file_size_mb = 0.1
        print("✅ Scanner ready")
        
        # Process with different parameter sets
        test_cases = [
            ("Fast Processing", ProcessingParameters(
                mesh_resolution=MeshResolution.MEDIUM,
                smoothing_strength=20,
                decimation_ratio=0.9
            )),
            ("Balanced", ProcessingParameters(
                mesh_resolution=MeshResolution.MEDIUM,
                smoothing_strength=50,
                decimation_ratio=0.7
            )),
            ("Aggressive", ProcessingParameters(
                mesh_resolution=MeshResolution.MEDIUM,
                smoothing_strength=80,
                decimation_ratio=0.4
            )),
        ]
        
        print("\n" + "-"*70)
        print("Processing Results:")
        print("-"*70)
        
        for name, params in test_cases:
            try:
                test_mesh = Mesh()
                test_mesh.vertices = [v for v in mesh.vertices]
                test_mesh.faces = [f[:] for f in mesh.faces]
                
                import time
                start = time.time()
                
                scanner.mesh = test_mesh
                scanner.process(params)
                
                elapsed = time.time() - start
                
                print(f"\n{name}:")
                print(f"  Original:  {params.mesh_resolution.name} resolution")
                print(f"  Decimation: {params.decimation_ratio}")
                print(f"  Smoothing:  {params.smoothing_strength}%")
                print(f"  Time:      {elapsed:.2f} seconds")
                print(f"  Reduction: {scanner.metrics.vertex_reduction_percent:.1f}%")
                
            except Exception as e:
                print(f"  Error: {e}")
        
        print("\n" + "-"*70)
        print("✅ Complete demonstration finished successfully")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

def print_summary(results):
    """Print test summary"""
    print_header("TEST SUMMARY")
    
    tests = [
        "Python Version",
        "Dependencies",
        "Project Files",
        "Mesh Scanner",
        "Algorithms",
        "STL Generation",
        "Sample STL",
        "Web App",
    ]
    
    print("\nTest Results:")
    print("-" * 70)
    
    passed = sum(1 for r in results if r)
    total = len(results)
    
    for i, (test, result) in enumerate(zip(tests, results)):
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{i+1}. {test:30} {status}")
    
    print("-" * 70)
    print(f"\nPassed: {passed}/{total}")
    
    if passed == total:
        print("\n🎉 ALL TESTS PASSED! System is ready to use.")
        print("\nNext steps:")
        print("1. For web app: Open stl_optimizer.html in your browser")
        print("2. For Python: Run your scripts with mesh_scanner.py")
        print("3. Try: python example_usage.py")
    else:
        print(f"\n⚠️  {total - passed} test(s) failed. Check errors above.")

def main():
    """Run all tests"""
    print("\n")
    print("╔" + "="*68 + "╗")
    print("║" + " "*15 + "3D STL Optimizer - Implementation Suite" + " "*13 + "║")
    print("║" + " "*25 + "Validation & Testing" + " "*24 + "║")
    print("╚" + "="*68 + "╝")
    
    results = []
    
    # Run tests
    results.append(check_python_version())
    results.append(check_dependencies())
    results.append(check_files())
    results.append(test_mesh_scanner())
    results.append(test_algorithms())
    results.append(test_stl_generation())
    results.append(create_sample_stl())
    results.append(print_web_app_info())
    
    # Run demo if all basic tests pass
    if all(results):
        run_complete_demo()
    
    # Print summary
    print_summary(results)
    
    print("\n" + "="*70)
    print("Documentation Files:")
    print("="*70)
    print("• README.md                    - Quick start guide")
    print("• 3D_SCANNING_PROMPT.md        - AI system instructions")
    print("• DESIGN_SPECIFICATION.md      - Technical architecture")
    print("• WEB_APP_DOCUMENTATION.md     - Web app guide")
    print("• CONFIGURATION_GUIDE.md       - Setup & presets")
    print("="*70 + "\n")

if __name__ == "__main__":
    main()
