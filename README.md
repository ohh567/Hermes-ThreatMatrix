# Hermes-ThreatMatrix 🛡️

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Version](https://img.shields.io/badge/version-v1.2.0-orange.svg)
![CyberSecurity](https://img.shields.io/badge/Domain-OSINT_SecOps-red.svg)
![Python](https://img.shields.io/badge/Python-3.10+-green.svg)
![LLM](https://img.io/badge/LLM-MiMo_V2.5-purple.svg)

> **基于多智能体协作的开源威胁情报（OSINT）与安全风控聚合中枢**

Hermes-ThreatMatrix 致力于利用超大上下文大模型（LLM）对全球零日漏洞（Zero-Day）、恶意代码流进行实时捕获、逻辑降噪与自动化定级预警。

---

## 🌟 核心特性

| 特性 | 描述 |
|------|------|
| 🔍 **分布式情报嗅探** | 实时捕获深网/暗网讨论、GitHub 敏感 Commit 及全球漏洞库更新 |
| 🧠 **长链逻辑研判** | 自动阅读并理解数十页的安全白皮书与二进制代码逆向分析记录 |
| ⚡ **自动化风险闭环** | 通过 Agent 将威胁定级并生成结构化修复方案，秒级触达安全团队 |
| 🤖 **多智能体协同** | Sniffer → Analyst → Alerter 三阶段流水线，各司其职 |
| 📊 **向量语义检索** | 基于 CVE 历史上下文的语义匹配，精准关联已知威胁 |

## 🏗️ 架构概览

```
┌─────────────────────────────────────────────────────────┐
│                   Hermes-ThreatMatrix                   │
├─────────────┬─────────────────┬─────────────────────────┤
│   Sniffer   │     Analyst     │        Alerter          │
│  (情报嗅探)  │    (逻辑研判)    │       (告警推送)        │
├─────────────┴─────────────────┴─────────────────────────┤
│              MiMo V2.5 (长上下文推理引擎)                │
├─────────────────────────────────────────────────────────┤
│    VectorDB (CVE 语义检索)  │  SQLite (结构化存储)       │
└─────────────────────────────────────────────────────────┘
```

## 🛠️ 技术栈

- **Agent Framework:** Hermes Agent / OpenClaw Architecture
- **LLM Engine:** MiMo-V2.5 API（长上下文 + 代码推理）
- **Vector DB:** ChromaDB（CVE 历史语义检索）
- **Data Storage:** SQLite / PostgreSQL
- **Language:** Python 3.10+

## 🚀 快速开始

### 安装

```bash
git clone https://github.com/ohh567/Hermes-ThreatMatrix.git
cd Hermes-ThreatMatrix
pip install -r requirements.txt
```

### 配置

```bash
cp config.example.yml config.yml
# 编辑 config.yml，填入你的 MiMo API Key 和通知配置
```

### 运行

```bash
# 启动全部 Agent
python -m threatmatrix start

# 仅运行嗅探模块
python -m threatmatrix sniffer

# 分析单个 CVE
python -m threatmatrix analyze --cve CVE-2026-XXXX
```

## 📁 项目结构

```
Hermes-ThreatMatrix/
├── threatmatrix/
│   ├── __init__.py
│   ├── __main__.py          # 入口
│   ├── config.py            # 配置加载
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── base.py          # Agent 基类
│   │   ├── sniffer.py       # 情报嗅探 Agent
│   │   ├── analyst.py       # 逻辑研判 Agent
│   │   └── alerter.py       # 告警推送 Agent
│   ├── llm/
│   │   ├── __init__.py
│   │   └── mimo_client.py   # MiMo API 客户端
│   ├── vectordb/
│   │   ├── __init__.py
│   │   └── cve_store.py     # CVE 向量存储
│   ├── sources/
│   │   ├── __init__.py
│   │   ├── github.py        # GitHub Commit 监控
│   │   ├── cve_feed.py      # CVE 数据源
│   │   └── osint.py         # OSINT 情报源
│   └── utils/
│       ├── __init__.py
│       └── notifier.py      # 通知工具
├── data/                    # 数据目录
├── logs/                    # 日志目录
├── config.example.yml       # 配置模板
├── requirements.txt
├── LICENSE
└── README.md
```

## 📋 路线图

- [x] v1.0 — 核心 Agent 框架搭建
- [x] v1.1 — MiMo 长上下文集成
- [ ] v1.2 — CVE 向量语义检索
- [ ] v1.3 — Web Dashboard
- [ ] v1.4 — 多租户支持 & API 开放

## 🤝 贡献

欢迎贡献！请参阅 [CONTRIBUTING.md](CONTRIBUTING.md) 了解详情。

## 📄 License

MIT License — 详见 [LICENSE](LICENSE)

---

<p align="center">
  <i>Built with ❤️ by Hermes Security Lab</i>
</p>
