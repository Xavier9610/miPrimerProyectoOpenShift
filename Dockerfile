FROM python:3.12-slim
WORKDIR /app
COPY hola_mundo.py .
CMD ["python", "hola_mundo.py"]
