#!/usr/bin/env python3
"""
AI Swarm Code Analyzer & Debugger - Automated Setup Script
For Virtusa Jatayu Season 4 Competition
"""

import os
import sys
import subprocess
import platform
import json
import urllib.request
from pathlib import Path

def print_banner():
    print("=" * 70)
    print("🤖 AI SWARM CODE ANALYZER & DEBUGGER - SETUP")
    print("=" * 70)
    print("🎯 For Virtusa Jatayu Season 4 Competition")
    print(f"🖥️  Platform: {platform.system()} {platform.release()}")
    print(f"🐍 Python: {sys.version.split()[0]}")
    print("=" * 70)

def check_python_version():
    print("\n📋 Checking Python version...")
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Error: Python 3.8+ required")
        print("📥 Download from: https://python.org/downloads/")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} - OK")
    return True

def run_command(command, description=""):
    print(f"\n🔄 {description}...")
    try:
        if isinstance(command, str):
            result = subprocess.run(command, shell=True, capture_output=True, text=True)
        else:
            result = subprocess.run(command, capture_output=True, text=True)
        
        if result.returncode != 0:
            print(f"❌ Failed: {result.stderr}")
            return False
        print(f"✅ {description} - Complete")
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def create_virtual_environment():
    venv_path = Path("venv")
    if venv_path.exists():
        print("\n📁 Virtual environment already exists")
        return True
    
    print("\n🔧 Creating virtual environment...")
    return run_command([sys.executable, "-m", "venv", "venv"], "Virtual environment creation")

def get_pip_command():
    if platform.system() == "Windows":
        return str(Path("venv") / "Scripts" / "pip")
    else:
        return str(Path("venv") / "bin" / "pip")

def get_python_command():
    if platform.system() == "Windows":
        return str(Path("venv") / "Scripts" / "python")
    else:
        return str(Path("venv") / "bin" / "python")

def upgrade_pip():
    pip_cmd = get_pip_command()
    return run_command([pip_cmd, "install", "--upgrade", "pip"], "Upgrading pip")

def create_requirements_file():
    print("\n📝 Creating requirements.txt...")
    
    # Core requirements for the competition
    requirements = """# Core Flask Dependencies
Flask==2.3.3
Flask-CORS==4.0.0
Flask-SocketIO==5.3.6
python-socketio==5.8.0
eventlet==0.33.3

# GitHub Integration
requests==2.31.0
PyGithub==1.58.2
GitPython==3.1.31

# Code Analysis Tools
pylint==2.17.4
bandit==1.7.5
flake8==6.0.0
mypy==1.4.1

# AI/ML Dependencies
numpy==1.24.3
pandas==2.0.3
scikit-learn==1.3.0

# Advanced AI (Optional - for competition features)
torch==2.0.1+cpu --index-url https://download.pytorch.org/whl/cpu
transformers==4.30.0
datasets==2.13.1

# Quantum Computing Simulation
qiskit==0.43.1
qiskit-aer==0.12.0

# Neuromorphic Computing Simulation
brian2==2.5.1
matplotlib==3.7.2

# Web Scraping & Analysis
beautifulsoup4==4.12.2
lxml==4.9.3
selenium==4.15.0

# Data Visualization
plotly==5.14.1
seaborn==0.12.2

# Development Tools
jupyter==1.0.0
black==23.3.0
pytest==7.4.0
coverage==7.2.7

# Performance & Monitoring
psutil==5.9.5
memory-profiler==0.60.0
"""
    
    try:
        with open("requirements.txt", "w") as f:
            f.write(requirements)
        print("✅ requirements.txt created")
        return True
    except Exception as e:
        print(f"❌ Error creating requirements.txt: {e}")
        return False

def install_basic_dependencies():
    print("\n📦 Installing basic dependencies...")
    pip_cmd = get_pip_command()
    
    basic_deps = [
        "Flask==2.3.3",
        "Flask-CORS==4.0.0", 
        "Flask-SocketIO==5.3.6",
        "requests==2.31.0",
        "numpy==1.24.3",
        "beautifulsoup4==4.12.2"
    ]
    
    for dep in basic_deps:
        if not run_command([pip_cmd, "install", dep], f"Installing {dep}"):
            print(f"⚠️  Warning: Failed to install {dep}")
    
    return True

def install_ai_dependencies():
    print("\n🧠 Installing AI/ML dependencies...")
    pip_cmd = get_pip_command()
    
    # Install PyTorch CPU version
    if not run_command([pip_cmd, "install", "torch", "torchvision", "torchaudio", "--index-url", "https://download.pytorch.org/whl/cpu"], "Installing PyTorch"):
        print("⚠️  Warning: PyTorch installation failed - some AI features may not work")
    
    # Install other AI libraries
    ai_deps = [
        "transformers==4.30.0",
        "scikit-learn==1.3.0",
        "pandas==2.0.3"
    ]
    
    for dep in ai_deps:
        if not run_command([pip_cmd, "install", dep], f"Installing {dep}"):
            print(f"⚠️  Warning: Failed to install {dep}")

def install_code_analysis_tools():
    print("\n🔍 Installing code analysis tools...")
    pip_cmd = get_pip_command()
    
    analysis_deps = [
        "pylint==2.17.4",
        "bandit==1.7.5",
        "flake8==6.0.0"
    ]
    
    for dep in analysis_deps:
        run_command([pip_cmd, "install", dep], f"Installing {dep}")



def test_installation():
    print("\n🧪 Testing installation...")
    
    python_cmd = get_python_command()
    
    test_script = '''
import sys
print("Testing imports...")

try:
    import flask
    print("✅ Flask imported successfully")
except ImportError as e:
    print(f"❌ Flask import failed: {e}")

try:
    import requests
    print("✅ Requests imported successfully")
except ImportError as e:
    print(f"❌ Requests import failed: {e}")

try:
    import numpy
    print("✅ NumPy imported successfully")
except ImportError as e:
    print(f"❌ NumPy import failed: {e}")

try:
    import torch
    print("✅ PyTorch imported successfully")
except ImportError as e:
    print("⚠️  PyTorch not available (AI features limited)")

print("\\n🎯 Basic installation test completed!")
'''
    
    try:
        result = subprocess.run([python_cmd, "-c", test_script], 
                               capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print("Warnings:", result.stderr)
        return True
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

def main():
    print_banner()
    
    if not check_python_version():
        return 1
    
    steps = [
        ("Creating virtual environment", create_virtual_environment),
        ("Upgrading pip", upgrade_pip),
        ("Creating requirements file", create_requirements_file),
        ("Installing basic dependencies", install_basic_dependencies),
        ("Installing AI dependencies", install_ai_dependencies),
        ("Installing code analysis tools", install_code_analysis_tools),
        ("Testing installation", test_installation)
    ]
    
    failed_steps = []
    
    for step_name, step_func in steps:
        try:
            if not step_func():
                failed_steps.append(step_name)
        except Exception as e:
            print(f"❌ Error in {step_name}: {e}")
            failed_steps.append(step_name)
    
    print("\n" + "=" * 70)
    print("📋 SETUP SUMMARY")
    print("=" * 70)
    
    if not failed_steps:
        print("🎉 Setup completed successfully!")
        print("\n🚀 Quick Start:")
        print("1. Activate virtual environment:")
        if platform.system() == "Windows":
            print("   venv\\Scripts\\activate")
        else:
            print("   source venv/bin/activate")
        print("3. Open browser:")
        print("   http://localhost:5000")
        print("\n🎪 For competition demo:")
        print("   python demo.py")
    else:
        print("⚠️  Setup completed with some issues:")
        for step in failed_steps:
            print(f"   ❌ {step}")
        print("\n💡 You can still try to run the application.")

    
    return 0 if not failed_steps else 1

if __name__ == "__main__":
    sys.exit(main())