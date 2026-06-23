"""
Example Usage and Testing Script for 3D Mesh Scanner

This script demonstrates how to use the mesh optimization system
with various real-world scenarios.
"""

from mesh_scanner import (
    Mesh3DScanner,
    ProcessingParameters,
    MeshResolution,
    Mesh,
    Vector3,
    STLParser
)


def create_demo_pyramid():
    """Create a simple pyramid mesh for testing"""
    mesh = Mesh()
    
    # Vertices
    mesh.add_vertex(Vector3(0, 0, 0))      # 0: base center
    mesh.add_vertex(Vector3(1, 0, 0))      # 1: base corner 1
    mesh.add_vertex(Vector3(0, 1, 0))      # 2: base corner 2
    mesh.add_vertex(Vector3(-1, 0, 0))     # 3: base corner 3
    mesh.add_vertex(Vector3(0, -1, 0))     # 4: base corner 4
    mesh.add_vertex(Vector3(0, 0, 1))      # 5: apex
    
    # Faces
    mesh.add_face(0, 1, 2)  # base
    mesh.add_face(0, 2, 3)  # base
    mesh.add_face(0, 3, 4)  # base
    mesh.add_face(0, 4, 1)  # base
    
    mesh.add_face(1, 5, 2)  # side
    mesh.add_face(2, 5, 3)  # side
    mesh.add_face(3, 5, 4)  # side
    mesh.add_face(4, 5, 1)  # side
    
    mesh.calculate_normals()
    return mesh


# ============================================================================
# EXAMPLE 1: Standard Quality Enhancement
# ============================================================================

def example_standard_enhancement():
    """Standard mesh enhancement with balanced parameters"""
    print("\n" + "="*70)
    print("EXAMPLE 1: Standard Quality Enhancement")
    print("="*70)
    
    scanner = Mesh3DScanner()
    
    # Create demo mesh
    demo_mesh = create_demo_pyramid()
    scanner.mesh = demo_mesh
    scanner.metrics['input_vertex_count'] = demo_mesh.vertex_count
    scanner.metrics['input_face_count'] = demo_mesh.face_count
    
    # Standard parameters for general use
    params = ProcessingParameters(
        mesh_resolution=MeshResolution.MEDIUM,
        smoothing_strength=30.0,
        decimation_ratio=0.8
    )
    
    # Process
    optimized_mesh = scanner.process(params)
    
    # Save result
    output_file = "example1_standard.stl"
    scanner.save(output_file)
    
    # Print report
    print(scanner.get_report())
    print(f"✅ Saved to {output_file}\n")


# ============================================================================
# EXAMPLE 2: 3D Printing Preparation
# ============================================================================

def example_3d_printing():
    """Optimize mesh for 3D printing - high detail, light smoothing"""
    print("\n" + "="*70)
    print("EXAMPLE 2: 3D Printing Optimization")
    print("="*70)
    
    scanner = Mesh3DScanner()
    
    # Create demo mesh
    demo_mesh = create_demo_pyramid()
    scanner.mesh = demo_mesh
    scanner.metrics['input_vertex_count'] = demo_mesh.vertex_count
    scanner.metrics['input_face_count'] = demo_mesh.face_count
    
    # Parameters for 3D printing: preserve detail, minimal smoothing
    params = ProcessingParameters(
        mesh_resolution=MeshResolution.HIGH,
        smoothing_strength=20.0,
        decimation_ratio=1.0  # Don't reduce faces
    )
    
    # Process
    optimized_mesh = scanner.process(params)
    
    # Save result
    output_file = "example2_3dprint.stl"
    scanner.save(output_file)
    
    print(scanner.get_report())
    print(f"✅ Saved to {output_file}\n")


# ============================================================================
# EXAMPLE 3: Web Visualization
# ============================================================================

def example_web_visualization():
    """Optimize for web display - aggressive compression"""
    print("\n" + "="*70)
    print("EXAMPLE 3: Web Visualization Optimization")
    print("="*70)
    
    scanner = Mesh3DScanner()
    
    # Create demo mesh
    demo_mesh = create_demo_pyramid()
    scanner.mesh = demo_mesh
    scanner.metrics['input_vertex_count'] = demo_mesh.vertex_count
    scanner.metrics['input_face_count'] = demo_mesh.face_count
    
    # Parameters for web: aggressive compression
    params = ProcessingParameters(
        mesh_resolution=MeshResolution.LOW,
        smoothing_strength=70.0,
        decimation_ratio=0.3
    )
    
    # Process
    optimized_mesh = scanner.process(params)
    
    # Save result
    output_file = "example3_web.stl"
    scanner.save(output_file)
    
    print(scanner.get_report())
    print(f"✅ Saved to {output_file}\n")


# ============================================================================
# EXAMPLE 4: CAD Import Compatibility
# ============================================================================

def example_cad_import():
    """Optimize for CAD software compatibility"""
    print("\n" + "="*70)
    print("EXAMPLE 4: CAD Import Compatibility")
    print("="*70)
    
    scanner = Mesh3DScanner()
    
    # Create demo mesh
    demo_mesh = create_demo_pyramid()
    scanner.mesh = demo_mesh
    scanner.metrics['input_vertex_count'] = demo_mesh.vertex_count
    scanner.metrics['input_face_count'] = demo_mesh.face_count
    
    # Parameters for CAD: balanced settings
    params = ProcessingParameters(
        mesh_resolution=MeshResolution.MEDIUM,
        smoothing_strength=40.0,
        decimation_ratio=0.6
    )
    
    # Process
    optimized_mesh = scanner.process(params)
    
    # Save result
    output_file = "example4_cad.stl"
    scanner.save(output_file)
    
    print(scanner.get_report())
    print(f"✅ Saved to {output_file}\n")


# ============================================================================
# EXAMPLE 5: Reverse Engineering
# ============================================================================

def example_reverse_engineering():
    """Maximum accuracy for reverse engineering"""
    print("\n" + "="*70)
    print("EXAMPLE 5: Reverse Engineering (Maximum Accuracy)")
    print("="*70)
    
    scanner = Mesh3DScanner()
    
    # Create demo mesh
    demo_mesh = create_demo_pyramid()
    scanner.mesh = demo_mesh
    scanner.metrics['input_vertex_count'] = demo_mesh.vertex_count
    scanner.metrics['input_face_count'] = demo_mesh.face_count
    
    # Parameters for reverse engineering: maximum detail
    params = ProcessingParameters(
        mesh_resolution=MeshResolution.ULTRA,
        smoothing_strength=10.0,
        decimation_ratio=1.0
    )
    
    # Process
    optimized_mesh = scanner.process(params)
    
    # Save result
    output_file = "example5_reverseeng.stl"
    scanner.save(output_file)
    
    print(scanner.get_report())
    print(f"✅ Saved to {output_file}\n")


# ============================================================================
# EXAMPLE 6: Batch Processing
# ============================================================================

def example_batch_processing():
    """Process multiple files with different parameters"""
    print("\n" + "="*70)
    print("EXAMPLE 6: Batch Processing Multiple Files")
    print("="*70)
    
    # Define batch jobs
    jobs = [
        ("batch_high_quality.stl", ProcessingParameters(
            mesh_resolution=MeshResolution.HIGH,
            smoothing_strength=30.0,
            decimation_ratio=0.9
        )),
        ("batch_balanced.stl", ProcessingParameters(
            mesh_resolution=MeshResolution.MEDIUM,
            smoothing_strength=40.0,
            decimation_ratio=0.6
        )),
        ("batch_compressed.stl", ProcessingParameters(
            mesh_resolution=MeshResolution.LOW,
            smoothing_strength=60.0,
            decimation_ratio=0.2
        )),
    ]
    
    for output_name, params in jobs:
        print(f"\nProcessing: {output_name}")
        
        scanner = Mesh3DScanner()
        demo_mesh = create_demo_pyramid()
        scanner.mesh = demo_mesh
        scanner.metrics['input_vertex_count'] = demo_mesh.vertex_count
        scanner.metrics['input_face_count'] = demo_mesh.face_count
        
        scanner.process(params)
        scanner.save(output_name)
        
        print(f"✅ Saved to {output_name}")
    
    print("\n" + "="*70)
    print("Batch processing complete!")
    print("="*70 + "\n")


# ============================================================================
# EXAMPLE 7: Parameter Comparison
# ============================================================================

def example_parameter_comparison():
    """Compare different smoothing strengths"""
    print("\n" + "="*70)
    print("EXAMPLE 7: Parameter Comparison (Smoothing Effects)")
    print("="*70)
    
    strengths = [0, 25, 50, 75, 100]
    results = []
    
    for strength in strengths:
        print(f"\nTesting smoothing strength: {strength}%")
        
        scanner = Mesh3DScanner()
        demo_mesh = create_demo_pyramid()
        scanner.mesh = demo_mesh
        scanner.metrics['input_vertex_count'] = demo_mesh.vertex_count
        scanner.metrics['input_face_count'] = demo_mesh.face_count
        
        params = ProcessingParameters(
            mesh_resolution=MeshResolution.MEDIUM,
            smoothing_strength=float(strength),
            decimation_ratio=0.7
        )
        
        scanner.process(params)
        
        results.append({
            'strength': strength,
            'output_faces': scanner.metrics['output_face_count'],
            'processing_time': scanner.metrics['processing_time_ms']
        })
    
    # Print comparison table
    print("\n" + "-"*70)
    print(f"{'Strength':<15} {'Output Faces':<20} {'Time (ms)':<20}")
    print("-"*70)
    
    for result in results:
        print(f"{result['strength']:<15} {result['output_faces']:<20} {result['processing_time']:<20.1f}")
    
    print("-"*70 + "\n")


# ============================================================================
# MAIN: Run All Examples
# ============================================================================

if __name__ == "__main__":
    print("\n" + "="*70)
    print("3D Mesh Scanner - Example Usage Demonstrations")
    print("="*70)
    
    # Run all examples
    example_standard_enhancement()
    example_3d_printing()
    example_web_visualization()
    example_cad_import()
    example_reverse_engineering()
    example_batch_processing()
    example_parameter_comparison()
    
    print("\n" + "="*70)
    print("All examples completed successfully!")
    print("="*70 + "\n")
