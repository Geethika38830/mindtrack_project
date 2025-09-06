import os

# Place your Google Perspective API key in an environment variable for safety
# PowerShell (Windows):   $env:PERSPECTIVE_API_KEY = "YOUR_KEY"
# cmd.exe (Windows):      set PERSPECTIVE_API_KEY=YOUR_KEY
# bash (Linux/Mac):       export PERSPECTIVE_API_KEY=YOUR_KEY

PERSPECTIVE_API_KEY = os.getenv("PERSPECTIVE_API_KEY", "")
