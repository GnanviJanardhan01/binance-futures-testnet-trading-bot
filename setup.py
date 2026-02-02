#!/usr/bin/env python3
"""
Setup script for Binance Futures Trading Bot.
Run: python setup.py
"""

import os
import sys
import subprocess
from pathlib import Path


def print_header(text):
    """Print a formatted header."""
    print("\n" + "=" * 70)
    print(f"  {text}")
    print("=" * 70 + "\n")


def print_step(step_num, text):
    """Print a step."""
    print(f"[Step {step_num}] {text}")


def check_python_version():
    """Check if Python version is adequate."""
    print_step(1, "Checking Python version...")
    
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"❌ Python 3.8+ required. You have {version.major}.{version.minor}")
        return False
    
    print(f"✓ Python {version.major}.{version.minor}.{version.micro} detected")
    return True


def check_dependencies():
    """Check if required packages are installed."""
    print_step(2, "Checking dependencies...")
    
    required = ['click', 'requests', 'dotenv']
    missing = []
    
    for package in required:
        try:
            if package == 'dotenv':
                __import__('dotenv')
            else:
                __import__(package)
            print(f"✓ {package} is installed")
        except ImportError:
            print(f"✗ {package} is missing")
            missing.append(package)
    
    return missing


def install_dependencies():
    """Install missing dependencies."""
    print_step(3, "Installing dependencies...")
    
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt", "-q"
        ])
        print("✓ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        print("Please run manually: pip install -r requirements.txt")
        return False


def setup_env_file():
    """Setup .env file from template."""
    print_step(4, "Setting up environment file...")
    
    env_file = Path(".env")
    env_example = Path(".env.example")
    
    if env_file.exists():
        print("✓ .env file already exists")
        return True
    
    if not env_example.exists():
        print("❌ .env.example not found")
        return False
    
    # Copy template
    env_file.write_text(env_example.read_text())
    print("✓ Created .env file from template")
    print("\n⚠️  IMPORTANT: Edit .env and add your API credentials!")
    print("   Get credentials from: https://testnet.binancefuture.com")
    
    return True


def create_logs_directory():
    """Create logs directory."""
    print_step(5, "Creating logs directory...")
    
    logs_dir = Path("logs")
    logs_dir.mkdir(exist_ok=True)
    print("✓ Logs directory ready")
    return True


def run_tests():
    """Run basic tests."""
    print_step(6, "Running tests...")
    
    try:
        result = subprocess.run(
            [sys.executable, "run_tests.py"],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            print("✓ All tests passed")
            return True
        else:
            print("⚠️  Some tests failed")
            print(result.stdout)
            return False
    except subprocess.TimeoutExpired:
        print("⚠️  Tests timed out")
        return False
    except Exception as e:
        print(f"⚠️  Could not run tests: {e}")
        return False


def print_next_steps():
    """Print next steps for the user."""
    print_header("Setup Complete!")
    
    print("Next Steps:")
    print()
    print("1. Edit .env file with your Binance API credentials:")
    print("   BINANCE_API_KEY=your_api_key")
    print("   BINANCE_API_SECRET=your_api_secret")
    print()
    print("2. Test your connection:")
    print("   python cli.py test")
    print()
    print("3. Place your first order:")
    print("   python cli.py place -s BTCUSDT -d BUY -t MARKET -q 0.001")
    print()
    print("4. Read the documentation:")
    print("   - README.md (full documentation)")
    print("   - QUICKSTART.md (quick start guide)")
    print()
    print("Need help? Check the logs at: logs/trading_bot.log")
    print()


def main():
    """Main setup function."""
    print_header("Binance Futures Trading Bot - Setup")
    
    # Change to script directory
    script_dir = Path(__file__).parent
    os.chdir(script_dir)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Check dependencies
    missing = check_dependencies()
    if missing:
        print(f"\n⚠️  Missing packages: {', '.join(missing)}")
        response = input("Install missing packages? (y/n): ").lower()
        if response == 'y':
            if not install_dependencies():
                sys.exit(1)
        else:
            print("Please install dependencies manually: pip install -r requirements.txt")
            sys.exit(1)
    
    # Setup environment file
    if not setup_env_file():
        sys.exit(1)
    
    # Create logs directory
    create_logs_directory()
    
    # Run tests
    run_tests()
    
    # Print next steps
    print_next_steps()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nSetup interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Setup failed: {e}")
        sys.exit(1)