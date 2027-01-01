FROM python:3.12-slim

WORKDIR /app

# Copy requirements first: Docker reuses this layer until they change.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py model.json ./

# Do not run as root inside the container.
RUN useradd --create-home appuser
USER appuser

EXPOSE 8000
CMD ["fastapi", "run", "app.py", "--port", "8000"]
