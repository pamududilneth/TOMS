FROM python:3.13-slim

WORKDIR /app

# Python runtime configuration
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install dependencies
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY app ./app

# Copy management scripts
COPY create_user.py ./
COPY migrate_add_*.py ./
COPY google_auth_setup.py ./

# Create persistent directories
RUN mkdir -p /app/data \
    /app/uploads \
    /app/exports \
    /app/credentials

EXPOSE 8000

# Start FastAPI
CMD ["uvicorn", "app.main:app", \
     "--host", "0.0.0.0", \
     "--port", "8000", \
     "--workers", "1"]