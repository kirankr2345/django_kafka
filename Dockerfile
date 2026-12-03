FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY kafka/ ./kafka/

EXPOSE 8000

CMD ["python", "kafka/manage.py", "runserver", "0.0.0.0:8000"]