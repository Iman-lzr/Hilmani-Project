from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.auth import verify_token  # CHANGÉ: ajout de "app."

security = HTTPBearer()

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """
    Dépendance pour obtenir l'utilisateur courant depuis le token
    """
    token = credentials.credentials
    user_info = verify_token(token)
    return user_info

def require_role(required_role: str):
    """
    Décorateur pour vérifier qu'un utilisateur a un rôle spécifique
    """
    async def role_checker(user_info: dict = Depends(get_current_user)):
        roles = user_info.get("realm_access", {}).get("roles", [])
        if required_role not in roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Rôle requis: {required_role}"
            )
        return user_info
    return role_checker