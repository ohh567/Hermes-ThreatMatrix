"""告警推送 Agent — 将研判结果推送至终端"""
from threatmatrix.agents import BaseAgent


class AlerterAgent(BaseAgent):
    """告警推送 Agent"""

    def __init__(self, config: dict = None):
        super().__init__("Alerter", config)
        self.channels = self.config.get("channels", [])

    def run(self):
        self.logger.info(f"告警通道: {[c['type'] for c in self.channels]}")

    def send_alert(self, report: dict):
        """推送告警"""
        for channel in self.channels:
            channel_type = channel.get("type", "")

            if channel_type == "telegram":
                self._send_telegram(report, channel)
            elif channel_type == "webhook":
                self._send_webhook(report, channel)
            else:
                self.logger.warning(f"未知通知通道: {channel_type}")

    def _send_telegram(self, report: dict, channel: dict):
        """Telegram 推送"""
        # TODO: 接入 Telegram Bot API
        self.logger.info(f"Telegram 告警: {report.get('cve_id')} [待实现]")

    def _send_webhook(self, report: dict, channel: dict):
        """Webhook 推送"""
        # TODO: 接入 Webhook
        self.logger.info(f"Webhook 告警: {report.get('cve_id')} [待实现]")
