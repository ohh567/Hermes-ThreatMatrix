"""配置加载模块"""
import os
import yaml
from pathlib import Path


def load_config(config_path: str = None) -> dict:
    """加载配置文件"""
    if config_path is None:
        config_path = Path(__file__).parent.parent / "config.yml"

    if not os.path.exists(config_path):
        raise FileNotFoundError(
            f"配置文件不存在: {config_path}\n"
            f"请复制 config.example.yml 为 config.yml 并填入配置"
        )

    with open(config_path, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    # 环境变量替换
    _resolve_env_vars(config)

    return config


def _resolve_env_vars(obj):
    """递归替换 ${ENV_VAR} 占位符"""
    if isinstance(obj, dict):
        for key, value in obj.items():
            if isinstance(value, str) and value.startswith("${") and value.endswith("}"):
                env_name = value[2:-1]
                obj[key] = os.environ.get(env_name, value)
            elif isinstance(value, (dict, list)):
                _resolve_env_vars(value)
    elif isinstance(obj, list):
        for i, item in enumerate(obj):
            if isinstance(item, str) and item.startswith("${") and item.endswith("}"):
                env_name = item[2:-1]
                obj[i] = os.environ.get(env_name, item)
            elif isinstance(item, (dict, list)):
                _resolve_env_vars(item)
