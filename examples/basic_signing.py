#!/usr/bin/env python3
"""
PHAM Blockchain - Basic Signing Example

Demonstrates how to sign a single file with PHAM.
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def main():
    print("=" * 70)
    print("PHAM Blockchain - Basic Signing Example")
    print("=" * 70)
    print()
    
    # Create a sample file to sign
    sample_code = '''#!/usr/bin/env python3
"""
Sample Code for PHAM Signing

This is a simple example to demonstrate PHAM blockchain signing.
"""

def greet(name):
    """Greet someone by name."""
    return f"Hello, {name}!"

def calculate_sum(a, b):
    """Calculate sum of two numbers."""
    return a + b

if __name__ == "__main__":
    print(greet("World"))
    print(f"Sum: {calculate_sum(5, 3)}")
'''
    
    # Write sample file
    sample_file = "sample_code.py"
    with open(sample_file, 'w') as f:
        f.write(sample_code)
    
    print(f"✅ Created sample file: {sample_file}")
    print()
    
    # Sign the file using command line
    print("📝 Signing file with PHAM...")
    print()
    print("Command:")
    print(f'python pham_sign.py {sample_file} \\')
    print('  --author "GNJz" \\')
    print('  --desc "Sample code for demonstration" \\')
    print('  --label "Basic example"')
    print()
    
    import subprocess
    result = subprocess.run([
        'python', 'pham_sign.py', sample_file,
        '--author', 'GNJz',
        '--desc', 'Sample code for demonstration',
        '--label', 'Basic example'
    ], capture_output=True, text=True)
    
    print(result.stdout)
    if result.stderr:
        print("Errors:", result.stderr)
    
    # Show the chain file
    chain_file = f"pham_chain_{sample_file.replace('.py', '')}.json"
    if os.path.exists(chain_file):
        print(f"✅ Chain file created: {chain_file}")
        print()
        print("📊 View chain:")
        print(f"python view_chains.py {chain_file}")
        print()
    
    print("=" * 70)
    print("✅ Basic signing complete!")
    print("=" * 70)
    print()
    print("Key takeaways:")
    print("1. PHAM signs your code with blockchain verification")
    print("2. Contribution score is calculated automatically")
    print("3. 6% cap ensures fair value distribution")
    print("4. Chain file provides immutable proof of authorship")
    print()
    print("Next steps:")
    print("- Try: python view_chains.py")
    print("- Read: PHILOSOPHY.md")
    print("- Explore: batch_signing.py")

if __name__ == "__main__":
    main()

