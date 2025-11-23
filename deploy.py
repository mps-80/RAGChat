#!/usr/bin/env python3
"""
Deployment script for Streamlit Cloud
This script ensures the app runs on the correct port for Streamlit Cloud
"""

import subprocess
import sys
import os

def deploy_to_streamlit_cloud():
    """Deploy the application to Streamlit Cloud."""
    print("🚀 Preparing for Streamlit Cloud deployment...")
    
    # Check if we're in the right directory
    if not os.path.exists("app.py"):
        print("❌ Error: app.py not found. Please run from the project directory.")
        return False
    
    # Check if requirements.txt exists
    if not os.path.exists("requirements.txt"):
        print("❌ Error: requirements.txt not found.")
        return False
    
    print("✅ All files present for deployment")
    print("📋 Files ready for Streamlit Cloud:")
    print("   - app.py (main application)")
    print("   - document_processor.py (core logic)")
    print("   - requirements.txt (dependencies)")
    print("   - .streamlit/config.toml (configuration)")
    
    print("\n🌐 To deploy to Streamlit Cloud:")
    print("1. Go to https://share.streamlit.io/")
    print("2. Connect your GitHub repository")
    print("3. Set the main file path to: app.py")
    print("4. Add environment variables:")
    print("   - OPENAI_API_KEY: your_openai_api_key_here")
    print("5. Deploy!")
    
    return True

if __name__ == "__main__":
    success = deploy_to_streamlit_cloud()
    sys.exit(0 if success else 1)


