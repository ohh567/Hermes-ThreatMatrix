"""Hermes-ThreatMatrix 入口"""
import argparse
import sys


def main():
    parser = argparse.ArgumentParser(description="Hermes-ThreatMatrix - 威胁情报聚合中枢")
    subparsers = parser.add_subparsers(dest="command", help="可用命令")

    # start 命令
    subparsers.add_parser("start", help="启动全部 Agent")

    # sniffer 命令
    subparsers.add_parser("sniffer", help="仅运行嗅探模块")

    # analyze 命令
    analyze_parser = subparsers.add_parser("analyze", help="分析单个 CVE")
    analyze_parser.add_argument("--cve", required=True, help="CVE 编号，如 CVE-2026-XXXX")

    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        sys.exit(1)

    print(f"[Hermes-ThreatMatrix] 执行命令: {args.command}")

    if args.command == "start":
        from threatmatrix.agents.pipeline import run_pipeline
        run_pipeline()
    elif args.command == "sniffer":
        from threatmatrix.agents.sniffer import SnifferAgent
        agent = SnifferAgent()
        agent.run_once()
    elif args.command == "analyze":
        from threatmatrix.agents.analyst import AnalystAgent
        agent = AnalystAgent()
        agent.analyze_cve(args.cve)


if __name__ == "__main__":
    main()
