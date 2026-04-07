from uuid import UUID
from datetime import datetime

from pydantic import BaseModel


# --- UserSkill schemas ---

class UserSkillCreate(BaseModel):
    skill_name: str
    self_level: str | None = None


class UserSkillRead(BaseModel):
    id: UUID
    skill_name: str
    self_level: str | None
    verified_level: str | None

    model_config = {"from_attributes": True}


# --- User schemas ---

class UserCreate(BaseModel):
    username: str
    target_position: str | None = None
    grade: str | None = None
    github_url: str | None = None
    skills: list[UserSkillCreate] = []


class UserUpdate(BaseModel):
    username: str | None = None
    target_position: str | None = None
    grade: str | None = None
    github_url: str | None = None
    profile_json: dict | None = None


class UserRead(BaseModel):
    id: UUID
    username: str
    target_position: str | None
    grade: str | None
    profile_json: dict | None
    github_url: str | None
    skills: list[UserSkillRead] = []
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
