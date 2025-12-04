#!/usr/bin/env python3
"""
FrankenStory Installation Verification Script
Checks that all required files and dependencies are in place.
"""

import os
import sys
import json

def check_file(path, description):
    """Check if a file exists."""
    exists = os.path.exists(path)
    status = "✓" if exists else "✗"
    print(f"{status} {description}: {path}")
    return exists

def check_directory(path, description):
    """Check if a directory exists."""
    exists = os.path.isdir(path)
    status = "✓" if exists else "✗"
    print(f"{status} {description}: {path}")
    return exists

def check_json_valid(path):
    """Check if JSON file is valid."""
    try:
        with open(path, 'r') as f:
            json.load(f)
        return True
    except:
        return False

def main():
    print("=" * 60)
    print("FrankenStory Installation Verification")
    print("=" * 60)
    print()
    
    all_good = True
    
    # Check backend files
    print("📦 Backend Files:")
    all_good &= check_file("backend/app.py", "Flask server")
    all_good &= check_file("backend/generator.py", "Story generator")
    all_good &= check_file("backend/glitch_engine.py", "Glitch engine")
    all_good &= check_file("backend/requirements.txt", "Python dependencies")
    all_good &= check_file("backend/utils/file_writer.py", "File writer")
    all_good &= check_file("backend/utils/state_manager.py", "State manager")
    print()
    
    # Check themes
    print("🎭 Horror Themes:")
    themes = [
        "backend/themes/haunted_manor.json",
        "backend/themes/old_ship.json",
        "backend/themes/abandoned_carnival.json",
        "backend/themes/cyber_crypt.json"
    ]
    for theme in themes:
        exists = check_file(theme, os.path.basename(theme))
        if exists and not check_json_valid(theme):
            print(f"  ⚠️  Warning: {theme} has invalid JSON")
            all_good = False
    print()
    
    # Check frontend files
    print("⚛️  Frontend Files:")
    all_good &= check_file("frontend/package.json", "Package config")
    all_good &= check_file("frontend/vite.config.js", "Vite config")
    all_good &= check_file("frontend/public/index.html", "HTML entry")
    all_good &= check_file("frontend/src/main.jsx", "React entry")
    all_good &= check_file("frontend/src/App.jsx", "Main app")
    print()
    
    # Check components
    print("🧩 React Components:")
    components = [
        "frontend/src/components/SceneCard.jsx",
        "frontend/src/components/KiroPane.jsx",
        "frontend/src/components/MapPanel.jsx",
        "frontend/src/components/ScorePanel.jsx",
        "frontend/src/components/GlitchOverlay.jsx"
    ]
    for comp in components:
        all_good &= check_file(comp, os.path.basename(comp))
    print()
    
    # Check styles
    print("🎨 Stylesheets:")
    all_good &= check_file("frontend/src/styles/app.css", "Main styles")
    all_good &= check_file("frontend/src/styles/glitch.css", "Glitch effects")
    print()
    
    # Check lib
    print("📚 Libraries:")
    all_good &= check_file("frontend/src/lib/api.js", "API client")
    print()
    
    # Check documentation
    print("📖 Documentation:")
    docs = [
        "README.md",
        "QUICKSTART.md",
        "PROJECT_SUMMARY.md",
        "architecture_diagram.md",
        "demo_script_pro.md",
        "devpost_submission_pro.md",
        "FUTURE_WORK.md",
        "kiro_prompts_pro.md"
    ]
    for doc in docs:
        all_good &= check_file(doc, os.path.basename(doc))
    print()
    
    # Check directories
    print("📁 Required Directories:")
    all_good &= check_directory("backend/kiro_generated", "Generated files folder")
    all_good &= check_directory("backend/themes", "Themes folder")
    all_good &= check_directory("backend/utils", "Utils folder")
    all_good &= check_directory("frontend/src/components", "Components folder")
    all_good &= check_directory("frontend/src/styles", "Styles folder")
    print()
    
    # Check Python dependencies
    print("🐍 Python Dependencies:")
    try:
        import flask
        print("✓ Flask installed")
    except ImportError:
        print("✗ Flask not installed - run: pip install -r backend/requirements.txt")
        all_good = False
    
    try:
        import flask_cors
        print("✓ Flask-CORS installed")
    except ImportError:
        print("✗ Flask-CORS not installed - run: pip install -r backend/requirements.txt")
        all_good = False
    print()
    
    # Check Node dependencies
    print("📦 Node Dependencies:")
    if os.path.exists("frontend/node_modules"):
        print("✓ Node modules installed")
    else:
        print("✗ Node modules not installed - run: cd frontend && npm install")
        all_good = False
    print()
    
    # Summary
    print("=" * 60)
    if all_good:
        print("✅ All checks passed! FrankenStory is ready to run.")
        print()
        print("To start the game:")
        print("  1. Backend:  cd backend && python app.py")
        print("  2. Frontend: cd frontend && npm run dev")
        print("  3. Open:     http://localhost:3000")
        print()
        print("Or use the startup scripts:")
        print("  Windows: start.bat")
        print("  Linux/Mac: ./start.sh")
    else:
        print("❌ Some checks failed. Please review the output above.")
        print()
        print("Common fixes:")
        print("  - Install Python deps: pip install -r backend/requirements.txt")
        print("  - Install Node deps: cd frontend && npm install")
        print("  - Check file paths and names")
    print("=" * 60)
    
    return 0 if all_good else 1

if __name__ == "__main__":
    sys.exit(main())
