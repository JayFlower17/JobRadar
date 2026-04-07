import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.user import User, UserSkill
from app.schemas.user import UserCreate, UserUpdate


async def create_user(session: AsyncSession, data: UserCreate) -> User:
    user = User(
        username=data.username,
        target_position=data.target_position,
        grade=data.grade,
        github_url=data.github_url,
    )
    for skill in data.skills:
        user.skills.append(
            UserSkill(skill_name=skill.skill_name, self_level=skill.self_level)
        )
    session.add(user)
    await session.commit()
    await session.refresh(user, attribute_names=["skills"])
    return user


async def get_user(session: AsyncSession, user_id: uuid.UUID) -> User | None:
    result = await session.execute(
        select(User).options(selectinload(User.skills)).where(User.id == user_id)
    )
    return result.scalar_one_or_none()


async def list_users(session: AsyncSession) -> list[User]:
    result = await session.execute(
        select(User).options(selectinload(User.skills)).order_by(User.created_at.desc())
    )
    return list(result.scalars().all())


async def update_user(
    session: AsyncSession, user_id: uuid.UUID, data: UserUpdate
) -> User | None:
    user = await get_user(session, user_id)
    if not user:
        return None
    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(user, field, value)
    await session.commit()
    await session.refresh(user, attribute_names=["skills"])
    return user


async def delete_user(session: AsyncSession, user_id: uuid.UUID) -> bool:
    user = await get_user(session, user_id)
    if not user:
        return False
    await session.delete(user)
    await session.commit()
    return True


async def add_user_skill(
    session: AsyncSession, user_id: uuid.UUID, skill_name: str, self_level: str | None
) -> UserSkill | None:
    user = await get_user(session, user_id)
    if not user:
        return None
    skill = UserSkill(user_id=user_id, skill_name=skill_name, self_level=self_level)
    session.add(skill)
    await session.commit()
    await session.refresh(skill)
    return skill
