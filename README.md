# LuxCalc · 企业工程科学计算引擎

`LuxCalc` 是面向研发实验室与工程团队的轻量级 Python 科学计算引擎（零外部依赖，仅使用 Python 标准库），支持表达式安全求值、结果格式化以及 CLI / JSON 集成。

> **当前版本（v0.1-broken）状态**：遗留原型代码存在语法错误与运算逻辑缺陷，目前**无法正常运行**，单元测试全部失败。等待通过 LoopForge 数字员工自动接单修复并迭代。

## 目录结构

```text
├── pyproject.toml
├── README.md
├── src/
│   └── luxcalc/
│       ├── __init__.py
│       ├── cli.py          # 命令行入口
│       ├── config.py       # 精度与输出格式配置
│       └── engine.py       # 核心表达式解析与求值引擎（当前损坏）
└── tests/
    └── test_basic.py       # 基础算术与安全校验单元测试
```

## 运行测试

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```
