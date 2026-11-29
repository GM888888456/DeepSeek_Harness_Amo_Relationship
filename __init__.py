# -*- coding: utf-8 -*-
"""我想永远陪着你-关系（Relationship）插件。"""

try:
    from .main import AmoRelationshipPlugin, PLUGIN_NAME, PLUGIN_VERSION
except ModuleNotFoundError as exc:
    # 允许纯数据层单测在未安装 AstrBot 的环境中导入包；
    # 真实插件运行时仍必须由 AstrBot 提供依赖并加载 main.py。
    if exc.name != "astrbot":
        raise
    AmoRelationshipPlugin = None
    PLUGIN_NAME = "DeepSeek_Harness_Amo_Relationship"
    PLUGIN_VERSION = "1.0.0"
except ImportError:
    from main import AmoRelationshipPlugin, PLUGIN_NAME, PLUGIN_VERSION

# 旧模块名兼容一个升级周期；新 metadata 只加载 AmoRelationshipPlugin。
AmoImagePlugin = AmoRelationshipPlugin

__all__ = ["AmoRelationshipPlugin", "AmoImagePlugin", "PLUGIN_NAME", "PLUGIN_VERSION"]
