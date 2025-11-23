FROM python:3.12-slim
WORKDIR /Tienda_online
COPY . .
CMD ["python", "main.py"]