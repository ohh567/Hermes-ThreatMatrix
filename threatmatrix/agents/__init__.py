"""Agent 基类"""
from abc import ABC, abstractmethod
from datetime import datetime
from typing import Optional
import logging

logger = logging.getLogger("threatmatrix")


class BaseAgent(ABC):
    """所有 Agent 的基类"""

    def __init__(self, name: str, config: dict = None):
        self.name = name
        self.config = config or {}
        self.logger = logging.getLogger(f"threatmatrix.{name}")
        self._start_time: Optional[datetime] = None

    def start(self):
        """启动 Agent"""
        self._start_time = datetime.now()
        self.logger.info(f"[{self.name}] Agent 启动")

    @abstractmethod
    def run(self):
        """执行 Agent 核心逻辑"""
        pass

    def stop(self):
        """停止 Agent"""
        self.logger.info(f"[{self.name}] Agent 停止")

    def run_once(self):
        """执行一次"""
        self.start()
        try:
            self.run()
        finally:
            self.stop()
