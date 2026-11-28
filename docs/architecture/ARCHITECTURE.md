# workbuddy-hr-skills 架构说明

## 目录与模块职责
- `guards/`：运行时防卡死与 Excel 公式修复守卫（`agent_reaper.py`、`xlsx_formula_healer.py`、`agent-preflight-guard`）。
- `scripts/`：独立 HR 业务核算与调度脚本。
- `skills/`：各业务技能包（每个技能均以 `SKILL.md` 为权威规范入口）。
- `tests/`：核心单元测试（含 `tests/__init__.py` 支持 `unittest discover` 与 `pytest`）。
- `ultra_modules/`：扩展能力库与统一入口 `hub.py`。
