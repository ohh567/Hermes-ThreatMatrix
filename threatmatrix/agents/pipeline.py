"""Pipeline — 三阶段 Agent 流水线"""
import time
import logging
from threatmatrix.agents.sniffer import SnifferAgent
from threatmatrix.agents.analyst import AnalystAgent
from threatmatrix.agents.alerter import AlerterAgent

logger = logging.getLogger("threatmatrix")


def run_pipeline(interval: int = 300):
    """运行三阶段 Agent 流水线

    Sniffer → Analyst → Alerter
    """
    logger.info("=== Hermes-ThreatMatrix Pipeline 启动 ===")

    config = {}  # TODO: 从 load_config() 加载

    sniffer = SnifferAgent(config)
    analyst = AnalystAgent(config)
    alerter = AlerterAgent(config)

    try:
        while True:
            logger.info("--- 新一轮扫描 ---")

            # 阶段 1: 嗅探
            sniffer.run_once()

            # 阶段 2: 研判 (TODO: 接收嗅探结果)
            analyst.run()

            # 阶段 3: 告警 (TODO: 接收研判结果)
            alerter.run()

            logger.info(f"本轮完成，等待 {interval}s...")
            time.sleep(interval)

    except KeyboardInterrupt:
        logger.info("Pipeline 收到中断信号，停止运行")
        sniffer.stop()
        analyst.stop()
        alerter.stop()
