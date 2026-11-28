# workbuddy-hr-skills 架构决策记录 (ADR)

## ADR-001: 补齐测试包标记与消除静默吞错
- **决策**：补齐 `tests/__init__.py` 与 `tests/ultra_modules/__init__.py`，清理 `.gitignore` 畸形转义并忽略 `.venv/`；将 `guards/` 与 `ultra_modules/hub.py` 中的静默 `except ...: pass` 改为显式日志记录。
- **防回归**：通过 `scripts/arch_check.py` 与 `.github/workflows/ci.yml` 强制门禁。
