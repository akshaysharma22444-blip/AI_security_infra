#!/bin/bash

##################################################
# SentinelAI Enterprise Governance Platform
# Startup Script
##################################################

echo "======================================="
echo "Starting SentinelAI Platform"
echo "Enterprise AI Governance Environment"
echo "======================================="

##################################################
# Activate Virtual Environment
##################################################

if [ -d "venv" ]; then

    echo "[INFO] Activating virtual environment"

    source venv/bin/activate

else

    echo "[WARNING] Virtual environment not found"
fi

##################################################
# Create Required Directories
##################################################

echo "[INFO] Creating required directories"

mkdir -p logs
mkdir -p mock_data
mkdir -p rag/documents
mkdir -p rag/vector_db

##################################################
# Validate Required Files
##################################################

echo "[INFO] Validating required files"

required_files=(
    "requirements.txt"
    "app/main.py"
    "mock_data/splunk_logs.json"
    "mock_data/netbox_devices.json"
)

for file in "${required_files[@]}"
do
    if [ ! -f "$file" ]; then

        echo "[ERROR] Missing file: $file"

        exit 1
    fi
done

##################################################
# Install Dependencies
##################################################

echo "[INFO] Installing dependencies"

pip install -r requirements.txt

##################################################
# Start FastAPI Application
##################################################

echo "[INFO] Starting FastAPI Server"

echo ""
echo "Swagger UI:"
echo "http://localhost:8000/docs"
echo ""

uvicorn app.main:app \
    --host 0.0.0.0 \
    --port 8000 \
    --reload
