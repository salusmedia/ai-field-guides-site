# AI Agent 安全与评测实战手册（生产落地版）

- **册次：** 第 2 册 / 共 6 册（工程师三部曲 · 第 2 册）
- **定价：** 早鸟 ¥29 / 常规价 ¥49（一次性买断，无续费）
- **交付格式：** 离线 ZIP（`AI_Agent_Security_Evals_Field_Guide_Complete_Bilingual.zip`，约 105 KB），内含独立中英双语 HTML（顶部一键切换 EN / 中文）并支持打印另存为 PDF
- **详情页：** https://ai-field-guides-site-production.up.railway.app/zh/products/agent-security-evals.html
- **小星火购买链接：** https://xiaostarfire.com/creators/ai-field-guides/products/ai-agent-5/
- **创作者主页：** https://xiaostarfire.com/creators/ai-field-guides/

## 简介
聚焦生产级 Agent 五大高危痛点——提示词注入、工具权限越界、评测指标漂移、循环调用烧钱与审计日志缺失。纯防御工程边界，含 10+ 本地互动实验、5 个 Python 3 标准库参考模块与 20 道自测题。

## 核心亮点
- 严格防御性边界：保护、沙箱隔离、评测与审计自有 AI Agent 应用，不含攻击性渗透内容
- 10+ 纯本地实验：间接注入防御、人工审批网关、白名单策略测试、裁判偏差校准、熔断器状态机
- 5 个 Python 3 标准库参考模块，可直接复制集成到工程流程
- 本地保存的 8 项上线前安全评分卡 + 5 道高频架构评审问答

## 章节目录
- **第 1 章：威胁建模与提示词注入防御** — 间接注入攻击/防御对比模拟、信任边界矩阵、Python 3 prompt_boundary.py 随机 Nonce 隔离代码与 4 道自测。
- **第 2 章：最小权限工具执行与沙箱隔离** — 权限范围与人工审批网关模拟、白名单策略测试（路径穿越 / SQL / HTTP Host）、Python 3 safe_tool_dispatcher.py 与 4 道自测。
- **第 3 章：确定性与大模型裁判评测框架** — 黄金数据集与评分标准实验、裁判偏差与校准模拟、Python 3 eval_harness.py CI 运行器与 4 道自测。
- **第 4 章：Agent 循环失控、成本治理与熔断器** — 30 天步数预算与 Token 风暴模拟、实时循环检测与熔断器状态机、Python 3 budget_circuit_breaker.py 与 4 道自测。
- **第 5 章：上线前红队回归、审计日志与验收** — 本地持久化 8 项上线前安全评分卡、脱敏 JSONL 审计日志构建实验、5 道高频架构评审问答、Python 3 audit_logger.py 与 4 道自测。

## 适合人群
- 正在部署或评审生产级工具调用 Agent 的后端、全栈、AI 应用工程师与技术负责人
- 希望上线前建立防御护栏、CI 评测与审计日志规范的工程团队

## 不适合人群
- 寻找攻击性渗透测试或漏洞利用技术的人士
- 想研究大模型预训练或 RLHF 数学推导的读者
- 尚未掌握基础编程语法的零基础初学者

## 说明
所有互动实验均在本地浏览器端 100% 离线运行，无需 API Key。模拟器内成本参数基于 2026 年末参考水平整理，仅供量级建模参考。
