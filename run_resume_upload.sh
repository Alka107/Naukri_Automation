#!/bin/bash

LOG_FILE="/Users/alkarani/Desktop/Naukri/log.txt"
PYTHON_PATH="/Library/Frameworks/Python.framework/Versions/3.12/bin/python3"

# Start logging section
echo "============================" >> "$LOG_FILE"
echo "Script started at $(date)" >> "$LOG_FILE"

# Run Python script and redirect output properly
"$PYTHON_PATH" "/Users/alkarani/Desktop/Naukri/resume_upload.py" >> "$LOG_FILE" 2>&1

# End logging section
echo "Script finished at $(date)" >> "$LOG_FILE"
echo "============================" >> "$LOG_FILE"
echo "" >> "$LOG_FILE"