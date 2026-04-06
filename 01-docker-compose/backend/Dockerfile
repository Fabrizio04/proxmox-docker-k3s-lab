# Partiamo da un'immagine Python leggera
FROM python:3.11-slim

# Cartella di lavoro
WORKDIR /app

# Copiamo i requisiti e installiamo
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiamo il resto del codice
COPY . .

# Comando per avviare FastAPI
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]
