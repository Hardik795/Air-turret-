import os
import subprocess
import sys

def install(package):
    """Function to install a package using pip"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"Successfully installed {package}")
    except Exception as e:
        print(f"Failed to install {package}. Error: {e}")

def main():
    """Main function to install the required libraries for the project"""
    print("Installing required libraries...")
    
    # List of required libraries
    required_libraries = [
        "opencv-python",  # For computer vision operations
        "numpy",          # For numerical computations
        "pyserial"        # For communication with Arduino
    ]
    
    # Install each library
    for library in required_libraries:
        install(library)
    
    print("\nAll libraries have been installed successfully!")
    print("You can now run your main Python script.")
    
if __name__ == "__main__":
    main()
