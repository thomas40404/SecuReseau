FROM python:3.12-slim

RUN apt-get update && apt-get install -y --no-install-recommends iputils-ping \
    && rm -rf /var/lib/apt/lists/*

# Flag récupérable uniquement via l'injection de commande sur /diagnostic
RUN echo 'FLAG{command_injection_diagnostic}' > /flag_command_injection.txt

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# La base SQLite est (re)créée au premier démarrage si absente.
CMD ["sh", "-c", "python app.py"]

EXPOSE 80
