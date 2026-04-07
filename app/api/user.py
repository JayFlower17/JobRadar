import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_session
from app.schemas.user import UserCreate, UserRead, UserUpdate, UserSkillCreate, UserSkillRead
from app.services.user import (
    add_user_skill,
    create_user,
    delete_user,
    get_user,
    list_users,
    update_user,
)

router = APIRouter(prefix="/users", tags=["users"])


@router.post("/", response_model=UserRead, status_code=201)
async def create_user_endpoint(
    data: UserCreate, session: AsyncSession = Depends(get_session)
):
    user = await create_user(session, data)
    return user


@router.get("/", response_model=list[UserRead])
async def list_users_endpoint(session: AsyncSession = Depends(get_session)):
    return await list_users(session)


@router.get("/{user_id}", response_model=UserRead)
async def get_user_endpoint(
    user_id: uuid.UUID, session: AsyncSession = Depends(get_session)
):
    user = await get_user(session, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.patch("/{user_id}", response_model=UserRead)
async def update_user_endpoint(
    user_id: uuid.UUID,
    data: UserUpdate,
    session: AsyncSession = Depends(get_session),
):
    user = await update_user(session, user_id, data)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.delete("/{user_id}", status_code=204)
async def delete_user_endpoint(
    user_id: uuid.UUID, session: AsyncSession = Depends(get_session)
):
    deleted = await delete_user(session, user_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="User not found")


@router.post("/{user_id}/skills", response_model=UserSkillRead, status_code=201)
async def add_skill_endpoint(
    user_id: uuid.UUID,
    data: UserSkillCreate,
    session: AsyncSession = Depends(get_session),
):
    skill = await add_user_skill(session, user_id, data.skill_name, data.self_level)
    if not skill:
        raise HTTPException(status_code=404, detail="User not found")
    return skill
