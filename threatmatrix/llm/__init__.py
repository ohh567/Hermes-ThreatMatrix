"""MiMo API 客户端"""
import httpx
from typing import Optional


class MiMoClient:
    """MiMo V2.5 API 客户端"""

    BASE_URL = "https://api.mimo.xiaomi.com/v1"

    def __init__(self, api_key: str, model: str = "MiMo-V2.5"):
        self.api_key = api_key
        self.model = model
        self.client = httpx.Client(
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            }
        )

    def chat(
        self,
        messages: list[dict],
        max_tokens: int = 4096,
        temperature: float = 0.3,
    ) -> str:
        """发送对话请求"""
        payload = {
            "model": self.model,
            "messages": messages,
            "max_tokens": max_tokens,
            "temperature": temperature,
        }

        response = self.client.post(f"{self.BASE_URL}/chat/completions", json=payload)
        response.raise_for_status()

        data = response.json()
        return data["choices"][0]["message"]["content"]

    def analyze_threat(self, threat_data: str, context: str = "") -> dict:
        """分析威胁情报"""
        system_prompt = """你是一个专业的网络安全分析师。
请分析以下威胁情报，给出：
1. 严重等级 (critical/high/medium/low/info)
2. 影响范围
3. 攻击手法分析
4. 修复建议
5. 结构化 JSON 输出"""

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"上下文:\n{context}\n\n威胁情报:\n{threat_data}"},
        ]

        response = self.chat(messages, max_tokens=8192)

        return {
            "raw_response": response,
            "model": self.model,
        }

    def close(self):
        self.client.close()
