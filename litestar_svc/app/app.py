import sys, asyncio, logging
from litestar import Litestar, get
from litestar.config.cors import CORSConfig

from .routes.offerwalls import OfferWallsController
from .logging_conf import setup_logging

if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

setup_logging()
log = logging.getLogger(__name__)
log.info("Litestar app initializing…")


@get(path="/healthz")
async def healthz() -> dict:
    logging.getLogger("healthz").info("healthz ping")
    return {"status": "ok"}


@get(path="/debug/log")
async def debug_log() -> dict:
    logging.getLogger("debug").warning("Manual debug log from /debug/log endpoint")
    return {"logged": True}


cors = CORSConfig(
    allow_origins=["*"],  # або список конкретних доменів
    allow_methods=["GET"],
    allow_headers=["*"],
)

app = Litestar(
    route_handlers=[healthz, debug_log, OfferWallsController],
    cors_config=cors,
)
