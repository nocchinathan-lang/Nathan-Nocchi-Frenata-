# main.py - il server che stima lo spazio di frenata
import joblib
import pandas as pd
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

# 1. creiamo l'applicazione e rendiamo raggiungibile la cartella static
app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

# 2. carichiamo il modello una sola volta, all'avvio del server
modello = joblib.load("modello_frenata.joblib")


# 3. i dati che il server riceve: stessi nomi e stesso ordine delle colonne del modello
class Auto(BaseModel):
    velocita_kmh: float
    peso_kg: float
    eta_pneumatici_anni: float


# 4. la pagina principale
@app.get("/")
def home():
    return FileResponse("static/index.html")


# 5. ping: controlla che il server sia acceso
@app.get("/ping")
def ping():
    return {"risposta": "pong"}


# 6. la previsione: tabella di una riga, predict, dizionario
@app.post("/previsione")
def previsione(auto: Auto):
    dati = pd.DataFrame([auto.model_dump()])
    spazio = modello.predict(dati)[0]
    return {"spazio_frenata_m": round(float(spazio), 1)}
