import logging
import os
from dotenv import load_dotenv

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(name)s | %(levelname)s | %(message)s",
)
logger = logging.getLogger(__name__)

load_dotenv()

APP_ENV = os.environ.get("APP_ENV", "production")   
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")

logger.info(f"Environment loaded: {APP_ENV}")
if not GEMINI_API_KEY or GEMINI_API_KEY == "demo_placeholder_key":
    logger.warning("GEMINI_API_KEY is missing or still using the placeholder")

def parse_timeout(raw_value: str) -> int:
    try:
        return int(raw_value)
    except ValueError as e:
        logger.error(f"Invalid timeout '{raw_value}': {e}. Falling back to 30.")
        return 30

TIMEOUT_SEC = parse_timeout("not_a_number")
logger.info(f"Active timeout: {TIMEOUT_SEC}s")