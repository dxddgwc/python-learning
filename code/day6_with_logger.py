import time
import logging
from contextlib import ContextDecorator


class Timer(ContextDecorator):
    def __init__(self, label: str, logger=None, extra=None):
        """
        :param label: 业务标签，如 'db.query'、'order.create'
        :param logger: logging.Logger 实例
        :param extra: 附加信息 dict
        """
        self.label = label
        logger = logger or logging.getLogger()

        logger.setLevel(logging.INFO)
        formatter = logging.Formatter(
            "%(asctime)s %(levelname)s %(message)s"
        )
        # 控制台
        console = logging.StreamHandler()
        console.setFormatter(formatter)

        # 文件
        file = logging.FileHandler("config/day6_with_logger.log")
        file.setFormatter(formatter)

        logger.addHandler(console)
        logger.addHandler(file)

        self.logger = logger
        self.extra = extra or {}
        print(f"[TIMER][START] {label}")

    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb):
        cost = (time.perf_counter() - self.start) * 1000  # ms

        log_data = {
            "label": self.label,
            "cost_ms": round(cost, 2),
            **self.extra,
        }

        if exc_type:
            self.logger.error(
                "[TIMER][FAILED] %(label)s cost=%(cost_ms)s ms",
                log_data,
                exc_info=True,
            )
        else:
            self.logger.info(
                "[TIMER][OK] %(label)s cost=%(cost_ms)s ms",
                log_data,
            )

        # False 表示：不吞异常，继续抛出
        return False

def query_db():
    time.sleep(0.1)
    print ("query db...")

def call_remote_service():
    time.sleep(0.2)
    print ("call remote service...")

with Timer("db.query"):
    query_db()

with Timer("service.call", extra={"user_id": 123}):
    call_remote_service()
