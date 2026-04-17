import logging

# from logging_config import setup_logging
# setup_logging(service_name="order_service")

logger = logging.getLogger(__name__)


def create_order(order_id):
    logger.info("create order start: %s", order_id)

    try:
        # 1 / 0
        logger.info("create order success: %s", order_id)
    except Exception:
        logger.exception("create order failed")
        raise
create_order(1)