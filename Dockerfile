# Use the same Python minor version as the project environment
FROM python:3.14-slim

# Set Working Directory
WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy rest of application code 
COPY . .

# Expose the API and optional Streamlit frontend ports
EXPOSE 8000
EXPOSE 8501

# Command to start Fastapi 
CMD ["uvicorn","backend:app","--host","0.0.0.0","--port","8000"]


