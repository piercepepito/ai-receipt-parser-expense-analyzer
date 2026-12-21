FROM python:3.13-slim

ENV PYTHONBUFFERED=1
ENV PYTHONWRITEBYTECODE=1

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["python", "-m", "app.telegram.bot"]