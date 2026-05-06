import logging

# 规定日志从什么级别开始输出，以及输出成什么格式。
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

logger = logging.getLogger("salesfollw-ai")

