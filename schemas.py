from pydantic import BaseModel
from typing import List


class UserProfile(BaseModel):
    role: str
    industry: str
    needs: List[str]
    offers: List[str]
    interests: List[str]


class MatchExplanation(BaseModel):
    reason: str
    icebreakers: List[str]


class UserUpdate(BaseModel):
    change_type: str
    details: str
    needs: List[str]
    offers: List[str]

class ReconnectionDraft(BaseModel):
    message: str
    reason: str

