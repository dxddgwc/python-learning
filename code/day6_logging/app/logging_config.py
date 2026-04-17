import logging
from logging.handlers import TimedRotatingFileHandler
import os


LOG_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "logs")
os.makedirs(LOG_DIR, exist_ok=True)


def setup_logging(
    level=logging.INFO,
    service_name="app",
):
    """
    生产级 logging 初始化
    """

    log_format = (
        "%(asctime)s | %(levelname)s | %(name)s | "
        "%(filename)s:%(lineno)d | %(message)s"
    )

    formatter = logging.Formatter(log_format)

    root_logger = logging.getLogger()
    root_logger.setLevel(level)

    # 防止重复 addHandler（非常关键）
    if root_logger.handlers:
        return

    # ===== 控制台日志 =====
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    # ===== 全量日志（按天切割）=====
    app_log = os.path.join(LOG_DIR, f"{service_name}.log")
    app_handler = TimedRotatingFileHandler(
        app_log,
        when="midnight",
        interval=1,
        backupCount=14,
        encoding="utf-8",
    )
    app_handler.setFormatter(formatter)

    # ===== 错误日志（只记录 ERROR 以上）=====
    error_log = os.path.join(LOG_DIR, f"{service_name}_error.log")
    error_handler = TimedRotatingFileHandler(
        error_log,
        when="midnight",
        interval=1,
        backupCount=30,
        encoding="utf-8",
    )
    error_handler.setLevel(logging.ERROR)
    error_handler.setFormatter(formatter)

    root_logger.addHandler(console_handler)
    root_logger.addHandler(app_handler)
    root_logger.addHandler(error_handler)
