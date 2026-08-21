FROM python:3.11-slim

WORKDIR /app

# Copy requirements first for faster Docker layer caching
COPY requirements.txt .

# Install dependencies without saving package cache
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the app code
COPY app.py .

CMD ["python", "app.py"]
