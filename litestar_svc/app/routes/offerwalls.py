from __future__ import annotations

import uuid
import logging
from litestar import Controller, get
from litestar.di import Provide
from litestar.exceptions import HTTPException
from sqlalchemy import text, select
from sqlalchemy.ext.asyncio import AsyncSession
from urllib.parse import urlparse, urlunparse

from ..db import get_session, SessionLocal
from ..models import Offer
from ..schemas.offerwalls import OfferWallOut, OfferAssignmentOut, OfferOut


def normalize_url_for_db(raw: str) -> str:
    raw = raw.strip()
    p = urlparse(raw)

    scheme = (p.scheme or "").lower()
    netloc = (p.netloc or "").lower()
    path = p.path or ""

    if path.endswith("/") and path != "/":
        path = path[:-1]
    elif path == "/":
        path = ""

    normalized = urlunparse((scheme, netloc, path, "", "", ""))

    if not scheme and netloc:
        normalized = urlunparse(("https", netloc, path, "", "", ""))

    return normalized


log = logging.getLogger(__name__)


class OfferWallsController(Controller):
    path = "/offerwalls"
    dependencies = {"session": Provide(get_session)}

    @get(path="/get_offer_names/", summary="List available offer names", sync_to_thread=False)
    async def get_offer_names(self, session: AsyncSession) -> dict:
        log.info("HIT /offerwalls/get_offer_names/ (start)")
        q = select(Offer.name).where(Offer.is_active.is_(True)).order_by(Offer.name.asc())
        rows = (await session.execute(q)).scalars().all()
        log.info("HIT /offerwalls/get_offer_names/ (ok) %d rows", len(rows))
        return {"offer_names": list(rows)}

    @get(path="/{token:str}", sync_to_thread=False)
    async def get_offerwall_by_token(self, token: str) -> OfferWallOut:
        log.info("HIT /offerwalls/{token}/ (start)")
        try:
            token_uuid = uuid.UUID(token)

            async with SessionLocal() as session:  # type: AsyncSession
                wall_row = await session.execute(
                    text(
                        """
                        SELECT token, name, url, description
                        FROM admin_panel_offerwall
                        WHERE token = :token
                    """
                    ),
                    {"token": token_uuid},
                )
                wall = wall_row.mappings().first()
                if not wall:
                    raise HTTPException(status_code=404, detail="OfferWall not found")

                offer_rows = await session.execute(
                    text(
                        """
                        SELECT
                            o.uuid,
                            o.id,
                            o.url,
                            o.is_active,
                            o.name,
                            o.sum_to,
                            o.term_to,
                            o.percent_rate
                        FROM admin_panel_offerwalloffer owf
                        JOIN admin_panel_offer o
                          ON owf.offer_id = o.uuid
                        WHERE owf.offer_wall_id = :ow_token
                        ORDER BY owf."order" ASC
                    """
                    ),
                    {"ow_token": token_uuid},
                )

                offers = [
                    OfferAssignmentOut(
                        offer=OfferOut(
                            uuid=r["uuid"],
                            id=r.get("id"),
                            url=r.get("url"),
                            is_active=bool(r["is_active"]),
                            name=r["name"],
                            sum_to=r.get("sum_to"),
                            term_to=r.get("term_to"),
                            percent_rate=r.get("percent_rate"),
                        )
                    )
                    for r in offer_rows.mappings()
                ]

                payload = OfferWallOut(
                    token=wall["token"],
                    name=wall.get("name"),
                    url=wall.get("url"),
                    description=wall.get("description"),
                    offer_assignments=offers,
                )
                log.info("HIT /offerwalls/{token}/ (ok)")
                return payload

        except HTTPException:
            log.exception("NOT FOUND /offerwalls/{token}/")
            raise
        except Exception:
            log.exception("FAILED /offerwalls/{token}/")
            raise HTTPException(status_code=500, detail="Internal Server Error")

    @get(path="/by-url", sync_to_thread=False)
    async def get_offerwall_by_url_query(self, url: str) -> OfferWallOut:
        log.info("BY-URL raw query param: %r", url)

        norm = normalize_url_for_db(url)
        log.info("BY-URL normalized(for-DB): %s", norm)

        try:
            async with SessionLocal() as session:  # type: AsyncSession
                sql_wall = text(
                    """
                        SELECT token, name, url, description
                        FROM admin_panel_offerwall
                        WHERE url = :url
                    """
                )
                log.info("BY-URL SQL WHERE url = :url | :url=%r", norm)

                wall_row = await session.execute(sql_wall, {"url": norm})
                wall = wall_row.mappings().first()

                if not wall:
                    log.warning("BY-URL no match in DB for: %r", norm)
                    raise HTTPException(status_code=404, detail="OfferWall not found")

                sql_offers = text(
                    """
                        SELECT
                            o.uuid,
                            o.url,
                            o.is_active,
                            o.name,
                            o.sum_to,
                            o.term_to,
                            o.percent_rate
                        FROM admin_panel_offerwalloffer AS owf
                        JOIN admin_panel_offer AS o
                          ON owf.offer_id = o.uuid           -- UUID джойн
                        WHERE owf.offer_wall_id = :ow_uuid    -- UUID токен стінки
                        ORDER BY owf."order" ASC
                    """
                )
                log.info("BY-URL load offers with :ow_uuid=%r", str(wall["token"]))

                offer_rows = await session.execute(sql_offers, {"ow_uuid": str(wall["token"])})
                offers = [
                    OfferAssignmentOut(
                        offer=OfferOut(
                            uuid=r["uuid"],
                            url=r.get("url"),
                            is_active=bool(r["is_active"]),
                            name=r["name"],
                            sum_to=r.get("sum_to"),
                            term_to=r.get("term_to"),
                            percent_rate=r.get("percent_rate"),
                        )
                    )
                    for r in offer_rows.mappings()
                ]

                payload = OfferWallOut(
                    token=wall["token"],
                    name=wall.get("name"),
                    url=wall.get("url"),
                    description=wall.get("description"),
                    offer_assignments=offers,
                )

                log.info("BY-URL OK -> token=%s, offers=%d", wall["token"], len(offers))
                return payload

        except HTTPException:
            log.exception("NOT FOUND /offerwalls/by-url")
            raise
        except Exception:
            log.exception("FAILED /offerwalls/by-url")
            raise HTTPException(status_code=500, detail="Internal Server Error")
