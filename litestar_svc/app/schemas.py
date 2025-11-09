from typing import Optional, List
from uuid import UUID
from pydantic import BaseModel


class OfferSchema(BaseModel):
    uuid: UUID
    id: Optional[int]
    url: Optional[str]
    is_active: bool
    name: str
    sum_to: Optional[str]
    term_to: Optional[int]
    percent_rate: Optional[int]


class OfferAssignmentSchema(BaseModel):
    offer: OfferSchema


class OfferWallDetailSchema(BaseModel):
    token: UUID
    name: Optional[str]
    url: Optional[str]
    description: Optional[str]
    offer_assignments: List[OfferAssignmentSchema]


class OfferNamesResponse(BaseModel):
    offer_names: list[str]
