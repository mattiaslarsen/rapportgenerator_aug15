from typing import List, Optional
from pydantic import BaseModel, Field


class Uppdrag(BaseModel):
    huvudroll: str
    kund: str
    period: str
    beskrivning: str
    andra_roller: Optional[List[str]] = None


class Utbildning(BaseModel):
    institution: Optional[str] = None
    inriktning: Optional[str] = None
    period: Optional[str] = None


class Språk(BaseModel):
    språk: Optional[str] = None
    nivå: Optional[str] = None


class ProfilSE(BaseModel):
    namn: str
    expertis: List[str] = Field(..., min_items=1)
    uppdrag: List[Uppdrag] = Field(..., min_items=1)
    epost: str
    telefon: str

    slogan: Optional[str] = None
    sammanfattning: Optional[str] = None
    utbildning: Optional[List[Utbildning]] = None
    språklista: Optional[List[Språk]] = None
    teknologier: Optional[List[str]] = None
    metoder: Optional[List[str]] = None
    verktyg: Optional[List[str]] = None
    certifieringar: Optional[List[str]] = None
    ort: Optional[str] = None
