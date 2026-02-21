from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from app.config import get_settings  # CHANGÉ: ajout de "app."
from app.auth import authenticate_user, verify_token  # CHANGÉ: ajout de "app."
from app.dependencies import get_current_user, require_role  # CHANGÉ: ajout de "app."

settings = get_settings()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")

# Création de l'application
app = FastAPI(
    title="ENT Authentication Service - EST Salé",
    description="Microservice d'authentification pour l'ENT",
    version="1.0.0"
)

# Configuration CORS pour le frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # URL de ton frontend React
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {
        "service": "ENT Auth Service",
        "status": "running",
        "docs": "/docs"
    }

@app.post("/login")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    """
    Endpoint de connexion
    """
    token = authenticate_user(form_data.username, form_data.password)
    return token

@app.get("/me")
async def get_me(user_info: dict = Depends(get_current_user)):
    """
    Récupère les infos de l'utilisateur connecté
    """
    return {
        "username": user_info.get("preferred_username"),
        "email": user_info.get("email"),
        "roles": user_info.get("realm_access", {}).get("roles", [])
    }

@app.get("/admin-only")
async def admin_endpoint(user_info: dict = Depends(require_role("admin"))):
    """
    Route réservée aux administrateurs
    """
    return {"message": "Bienvenue administrateur", "user": user_info.get("preferred_username")}

@app.get("/teacher-only")
async def teacher_endpoint(user_info: dict = Depends(require_role("teacher"))):
    """
    Route réservée aux enseignants
    """
    return {"message": "Bienvenue enseignant", "user": user_info.get("preferred_username")}

@app.get("/student-only")
async def student_endpoint(user_info: dict = Depends(require_role("student"))):
    """
    Route réservée aux étudiants
    """
    return {"message": "Bienvenue étudiant", "user": user_info.get("preferred_username")}

@app.get("/verify-token")
async def verify_token_endpoint(token: str = Depends(oauth2_scheme)):
    """
    Endpoint pour vérifier un token (utilisé par les autres microservices)
    """
    user_info = verify_token(token)
    return {"valid": True, "user": user_info}