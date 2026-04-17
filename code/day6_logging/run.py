from app.logging_config import setup_logging
import logging

setup_logging(service_name="order_service")

logger = logging.getLogger(__name__)

logger.info("service started22")
