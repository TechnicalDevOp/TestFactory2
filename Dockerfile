# Use Python 3.13 slim image as base
FROM python:3.13-slim

# Set working directory in container
WORKDIR /app

# Copy requirements file first (for better caching)
COPY requirements.txt .

# Install Python dependencies (though we don't have any external deps)
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code
COPY main.py .
COPY README.md .

# Create a non-root user for security
RUN adduser --disabled-password --gecos '' testuser && \
    chown -R testuser:testuser /app
USER testuser

# Set the command to run the application
CMD ["python", "main.py"]