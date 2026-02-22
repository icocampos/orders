from fastapi import APIRouter

auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.get("/")
async def get_auth():
    """
    Endpoint for authentication."""
    return {"message": "Authentication endpoint"}