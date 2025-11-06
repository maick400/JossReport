FROM python:3
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
# CMD [ "fastapi","dev","main.py",""]
CMD [ "gunicorn", "-k" ,"uvicorn.workers.UvicornWorker", "main:app", "--workers", "8", "--bind", "0.0.0.0:8000"]  