import os
import sys
import subprocess
import platform
from pathlib import Path

def create_virtual_env():
    """Create a virtual environment"""
    print("Creating virtual environment...")
    try:
        subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
        print("Virtual environment created successfully!")
    except subprocess.CalledProcessError as e:
        print(f"Error creating virtual environment: {e}")
        sys.exit(1)

def get_venv_python():
    """Get the python executable path in the virtual environment"""
    if platform.system() == "Windows":
        return os.path.join("venv", "Scripts", "python.exe")
    return os.path.join("venv", "bin", "python")

def get_venv_pip():
    """Get the pip executable path in the virtual environment"""
    if platform.system() == "Windows":
        return os.path.join("venv", "Scripts", "pip.exe")
    return os.path.join("venv", "bin", "pip")

def upgrade_pip():
    """Upgrade pip to latest version"""
    print("Upgrading pip...")
    try:
        subprocess.run([get_venv_pip(), "install", "--upgrade", "pip"], check=True)
        print("Pip upgraded successfully!")
    except subprocess.CalledProcessError as e:
        print(f"Error upgrading pip: {e}")
        sys.exit(1)

def install_requirements():
    """Install requirements from requirements.txt"""
    print("Installing requirements...")
    try:
        subprocess.run([get_venv_pip(), "install", "-r", "requirements.txt"], check=True)
        print("Requirements installed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"Error installing requirements: {e}")
        sys.exit(1)

def setup_env_file():
    """Create .env file if it doesn't exist"""
    env_path = Path(".env")
    if not env_path.exists():
        print("Creating .env file...")
        with open(env_path, "w") as f:
            f.write("""# OpenAI API Key
OPENAI_API_KEY=your_openai_api_key_here

# Flask Settings
FLASK_ENV=development
FLASK_DEBUG=1

# Database Settings
DATABASE_URL=sqlite:///./test.db

# Redis Settings (for caching)
REDIS_URL=redis://localhost:6379/0

# Service Ports
GATEWAY_PORT=5000
HEALTH_PORT=5001
FINANCE_PORT=5002
EDUCATION_PORT=5003
AGRICULTURE_PORT=5004
""")
        print(".env file created! Please update it with your actual values.")

def main():
    """Main installation script"""
    print("Starting installation process...")
    
    # Create virtual environment
    if not os.path.exists("venv"):
        create_virtual_env()
    
    # Upgrade pip
    upgrade_pip()
    
    # Install requirements
    install_requirements()
    
    # Setup environment file
    setup_env_file()
    
    print("\nInstallation completed successfully!")
    print("\nNext steps:")
    print("1. Update the .env file with your OpenAI API key and other settings")
    print("2. Activate the virtual environment:")
    if platform.system() == "Windows":
        print("   - Run: .\\venv\\Scripts\\activate")
    else:
        print("   - Run: source venv/bin/activate")
    print("3. Start the services:")
    print("   - Run: python app.py in each agent directory")

if __name__ == "__main__":
    main()