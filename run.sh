#!/bin/bash

# Activate the virtual environment
source venv/bin/activate

# Run the FastAPI application
echo "Starting ApartmentFinder..."
uvicorn app.main:app --reload --port 8000
