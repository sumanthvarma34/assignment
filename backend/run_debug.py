
import sys
import subprocess
import os

def install(package):
    print(f"Installing {package}...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

def main():
    print(f"Python executable: {sys.executable}")
    print(f"CWD: {os.getcwd()}")
    
    requirements = ["fastapi", "uvicorn[standard]", "sqlalchemy", "pydantic", "pydantic-settings"]
    
    for req in requirements:
        try:
            package_name = req.split('[')[0] if '[' in req else req
            __import__(package_name)
            print(f"{package_name} is already installed.")
        except ImportError:
            print(f"{req} not found. Attempting to install...")
            try:
                install(req)
                print(f"Successfully installed {req}")
            except Exception as e:
                print(f"Failed to install {req}: {e}")
                
    print("Starting uvicorn...")
    try:
        import uvicorn
        uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True, app_dir=".")
    except Exception as e:
        print(f"Failed to start uvicorn: {e}")

if __name__ == "__main__":
    main()
