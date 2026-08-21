FROM python:3.11-slim

# Prevent Python from writing bytecode (.pyc) and ensure unbuffered output for logs
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Leverage Docker layer caching: install requirements before copying source code
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY ./app ./app

EXPOSE 8000

# Run Uvicorn using the exec form to allow graceful shutdowns
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
