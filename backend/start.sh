#!/bin/bash
set -e

echo "Creating database tables..."
python -c "from app.core.database import Base, engine; from app.models import *; Base.metadata.create_all(bind=engine)"

echo "Starting FastAPI server..."
uvicorn app.main:app --host 0.0.0.0 --port 8000
