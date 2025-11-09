from pydantic import BaseModel, AnyUrl
from typing import Optional, List
from uuid import UUID


class OfferOut(BaseModel):
    uuid: UUID
    id: Optional[int] = None
    url: Optional[AnyUrl] = None
    is_active: bool
    name: str
    sum_to: Optional[str] = None
    term_to: Optional[int] = None
    percent_rate: Optional[int] = None


class OfferAssignmentOut(BaseModel):
    offer: OfferOut


class OfferWallOut(BaseModel):
    token: UUID
    name: Optional[str] = None
    url: Optional[AnyUrl] = None
    description: Optional[str] = None
    offer_assignments: List[OfferAssignmentOut] = []
