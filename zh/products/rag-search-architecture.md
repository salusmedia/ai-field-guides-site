# 企业级 RAG 与搜索架构实战手册（生产落地版）

- **册次：** 第 3 册 / 共 6 册（工程师三部曲 · 第 3 册）
- **定价：** 早鸟 ¥29 / 常规价 ¥49（一次性买断，无续费）
- **交付格式：** 离线 ZIP（`RAG_Search_Architecture_Field_Guide_Complete_Bilingual.zip`，约 115 KB），内含独立中英双语 HTML（顶部一键切换 EN / 中文）并支持打印另存为 PDF
- **详情页：** https://ai-field-guides-site-production.up.railway.app/zh/products/rag-search-architecture.html
- **小星火购买链接：** https://xiaostarfire.com/creators/ai-field-guides/products/rag/
- **创作者主页：** https://xiaostarfire.com/creators/ai-field-guides/

## 简介
「工程师三部曲」收官之作。含「何时不用 RAG」决策矩阵、纯本地混合检索融合实验（BM25 + 向量 + RRF）、5 个实测通过单元测试的 Python 3 标准库模块与 20 道分级自测题。

## 核心亮点
- 总览页内置「何时不用 RAG」决策矩阵，避免过度设计陷阱
- 纯本地实验：分块边界预览、BM25 + 向量 + RRF 融合竞技场、U 型排序模拟、引用核验、多租户 ACL 泄密防御与 Recall@K / MRR 计算器
- 5 个通过单元测试的 Python 3 标准库参考模块
- 20 道分级自测题 + 5 道硬核系统设计面试问答

## 章节目录
- **第 1 章：文档解析、切块策略与元数据设计** — 表格撕裂与孤立标题复盘、带边界案例的切块/重叠模拟器、structure_aware_chunker.py 与 4 道自测。
- **第 2 章：混合检索：BM25 + 向量 + RRF** — 排序融合竞技场、查询改写演练、hybrid_bm25_rrf.py 评分器与 4 道自测。
- **第 3 章：两阶段精排、上下文打包与延迟控制** — Top-K 成本与 SLA 实验、中间位置遗忘 U 型排序模拟、context_packer.py 与 4 道自测。
- **第 4 章：引用溯源、事实核验与拒答阈值** — 引用漂移核验器、拒答阈值权衡演练、citation_validator.py 与 4 道自测。
- **第 5 章：数据新鲜度、ACL 权限与 RAG 评测** — 多租户 ACL 泄密防御模拟、Recall@K / MRR 计算器、本地清单、5 道面试问答、rag_eval_metrics.py 与 4 道自测。

## 适合人群
- 已经跑通 Demo、正准备把搜索和 RAG 推向真实用户的软件与 AI 应用工程师
- 需要排查召回下滑、引用漂移、延迟膨胀或多租户权限边界的技术负责人

## 不适合人群
- 想从零训练 Embedding 向量模型的读者
- 尚未掌握基础编程与 Python 语法的零基础初学者

## 说明
所有互动实验均在本地浏览器端 100% 离线运行，无需 API Key。模拟器内成本参数基于 2026 年末参考水平整理，仅供量级建模参考。
