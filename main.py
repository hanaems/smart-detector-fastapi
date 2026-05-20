from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from routers import users, items

# Créer les tables automatiquement au démarrage
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Smart Detector API",
    description="Backend REST pour l'application Smart Detector — Classification d'images TFLite",
    version="1.0.0"
)

# CORS — autoriser toutes les origines pour le dev
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inclure les routers
app.include_router(users.router)
app.include_router(items.router)

@app.get("/")
def root():
    return {"status": "ok", "message": "Smart Detector API is running"}
