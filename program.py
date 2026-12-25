
import os
import sys
import runpy

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Adaugam Backend/Classes in Python path
backend_path = os.path.join(BASE_DIR, "Backend", "Classes")
sys.path.insert(0, backend_path)

# Setam directorul de lucru la Frontend
os.chdir(os.path.join(BASE_DIR, "Frontend"))

# Pornim frontend-ul
frontend_path = os.path.join(BASE_DIR, "Frontend", "Frontend.py")

runpy.run_path(frontend_path, run_name="__main__")
