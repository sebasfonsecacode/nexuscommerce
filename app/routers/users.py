from fastapi import APIRouter, Depends
from app.schemas.user import UserOut
from app.dependencies import get_current_user, get_current_admin_user

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/me", response_model=UserOut)
def get_my_profile(current_user = Depends(get_current_user)):
    return current_user

@router.get("/admin-panel")
def admin_only_route(admin_user = Depends(get_current_admin_user)):
    return {
        "message": f"¡Bienvenido al panel secreto, {admin_user.full_name or 'Jefe'}!",
        "role": admin_user.role
    }