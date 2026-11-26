FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

# Том с БД будет подключён сюда
VOLUME ["/data"]

CMD ["python", "app.py"]
