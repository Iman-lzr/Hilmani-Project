from keycloak import KeycloakOpenID, KeycloakError
from fastapi import HTTPException, status
from app.config import get_settings  # CHANGÉ: ajout de "app."

settings = get_settings()

# Initialisation du client Keycloak
keycloak_openid = KeycloakOpenID(
    server_url=settings.KEYCLOAK_SERVER_URL,
    client_id=settings.KEYCLOAK_CLIENT_ID,
    realm_name=settings.KEYCLOAK_REALM,
    client_secret_key=settings.KEYCLOAK_CLIENT_SECRET,
)

def authenticate_user(username: str, password: str):
    """
    Authentifie un utilisateur avec Keycloak
    """
    try:
        token = keycloak_openid.token(
            username=username,
            password=password,
            grant_type="password"
        )
        return token
    except KeycloakError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Nom d'utilisateur ou mot de passe incorrect"
        )

def verify_token(token: str):
    """
    Vérifie si un token JWT est valide
    """
    try:
        # Vérification via Keycloak
        user_info = keycloak_openid.userinfo(token)
        return user_info
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token invalide ou expiré"
        )

def get_user_roles(token: str):
    """
    Récupère les rôles de l'utilisateur depuis le token
    """
    user_info = verify_token(token)
    return user_info.get("realm_access", {}).get("roles", [])