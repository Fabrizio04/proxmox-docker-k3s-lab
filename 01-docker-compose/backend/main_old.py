from fastapi import FastAPI
import redis
import os

app = FastAPI()

# Connessione a Redis (usiamo il nome del servizio nel compose!)
cache = redis.Redis(host='redis-cache', port=6379, decode_responses=True)

@app.get("/")
async def root():
    # Proviamo a scrivere e leggere da Redis
    cache.incr('visite')
    volte = cache.get('visite')

    return {
        "messaggio": "Ciao Fabrizio! La tua stack personalizzata funziona!",
        "database_statico": "PostgreSQL pronto",
        "database_dinamico": "MongoDB pronto",
        "cache_redis_contatore": f"Questa pagina è stata vista {volte} volte"
    }
