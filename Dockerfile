### CONTRUCCION docker build
FROM python:3.12-slim

WORKDIR /app

COPY hola_mundo.py .

EXPOSE 8000

CMD ["python", "hola_mundo.py"]
