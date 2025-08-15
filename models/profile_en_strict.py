from typing import List, Optional
from pydantic import BaseModel, Field, validator


class Assignment(BaseModel):
    main_role: str
    client: str
    period: str
    description: str
    other_roles: Optional[List[str]] = None


class Education(BaseModel):
    institution: Optional[str] = None
    focus: Optional[str] = None
    period: Optional[str] = None


class Language(BaseModel):
    language: Optional[str] = None
    level: Optional[str] = None


class ProfileEN(BaseModel):
    name: str
    expertise: List[str] = Field(..., min_items=1)
    assignments: List[Assignment] = Field(..., min_items=1)
    email: str
    phone: str

    slogan: Optional[str] = None
    summary: Optional[str] = None
    educations: Optional[List[Education]] = None
    languages: Optional[List[Language]] = None
    technologies: Optional[List[str]] = None
    methods: Optional[List[str]] = None
    tools: Optional[List[str]] = None
    certifications: Optional[List[str]] = None
    location: Optional[str] = None
