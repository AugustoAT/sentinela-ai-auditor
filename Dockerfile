FROM python:3.9-slim

WORKDIR /app

# Copiamos la lista de librerías e instalamos
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiamos el código
COPY main.py .

# Comando para iniciar
CMD ["python", "main.py"]