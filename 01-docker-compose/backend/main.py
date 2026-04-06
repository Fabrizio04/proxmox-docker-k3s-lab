from fastapi import FastAPI
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import Column, Integer, String
from sqlalchemy.future import select
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId # Serve per gestire gli ID di Mongo
from fastapi.middleware.cors import CORSMiddleware
import os

# Connessione a MongoDB
mongo_client = AsyncIOMotorClient(os.getenv("MONGO_URL"))
mongo_db = mongo_client.fastapi_db
collection = mongo_db.logs

DATABASE_URL = os.getenv("DATABASE_URL")

# Setup motore asincrono
engine = create_async_engine(DATABASE_URL, echo=True)
async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
Base = declarative_base()

# Definizione della tabella
class Nota(Base):
    __tablename__ = "note"
    id = Column(Integer, primary_key=True)
    contenuto = Column(String)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In produzione metteremo solo 'http://app.local'
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all) # Crea la tabella se non esiste

@app.post("/nota/")
async def crea_nota(testo: str):
    async with async_session() as session:
        nuova_nota = Nota(contenuto=testo)
        session.add(nuova_nota)
        await session.commit()
        return {"status": "Nota salvata!"}

@app.get("/note/")
async def leggi_note():
    async with async_session() as session:
        result = await session.execute(select(Nota))
        note = result.scalars().all()
        return {"note": note}


@app.post("/log/")
async def crea_log(azione: str, dettaglio: dict):
    # Qui salviamo un oggetto JSON libero (dinamico!)
    nuovo_log = {"azione": azione, "dettaglio": dettaglio}
    result = await collection.insert_one(nuovo_log)
    return {"id": str(result.inserted_id), "status": "Log salvato su MongoDB!"}

@app.get("/logs/")
async def leggi_logs(limit: int = 10):
    async with async_session() as session: # Questo serve se vuoi loggare l'operazione su Postgres
        # Recuperiamo i log da MongoDB
        cursor = collection.find().sort("_id", -1).limit(limit)
        logs = await cursor.to_list(length=limit)

        # Piccolo trick: convertiamo l'ObjectId di Mongo in stringa per il JSON
        for log in logs:
            log["_id"] = str(log["_id"])

        return {"logs": logs}
