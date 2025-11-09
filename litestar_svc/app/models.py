from typing import Optional
from uuid import UUID
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, Integer, Boolean, ForeignKey


class Base(DeclarativeBase):
    pass


class Offer(Base):
    __tablename__ = "admin_panel_offer"

    uuid: Mapped[UUID] = mapped_column(primary_key=True)
    id: Mapped[int] = mapped_column(Integer)
    url: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    name: Mapped[str] = mapped_column(String, unique=True)
    sum_to: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    term_to: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    percent_rate: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)


class OfferWall(Base):
    __tablename__ = "admin_panel_offerwall"

    token: Mapped[UUID] = mapped_column(primary_key=True)
    name: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    url: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    description: Mapped[Optional[str]] = mapped_column(String, nullable=True)


class OfferWallOffer(Base):
    __tablename__ = "admin_panel_offerwalloffer"

    id: Mapped[int] = mapped_column(primary_key=True)
    offer_wall_id: Mapped[UUID] = mapped_column(
        ForeignKey("admin_panel_offerwall.token", ondelete="CASCADE"),
        name="offer_wall_id",
    )
    offer_id: Mapped[UUID] = mapped_column(
        ForeignKey("admin_panel_offer.uuid", ondelete="CASCADE"),
        name="offer_id",
    )

    order: Mapped[int] = mapped_column(Integer, default=0)
