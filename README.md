# AI-for-Automotive-Engineering-Demos

本项目是结合个人汽车工程背景与 AI 技术，探索大语言模型（LLM）在传统工程研发中落地可能性的两个最小可行性（MVP）Demo。

## 目录
1. **CAD 自动化脚本生成 (CAD Agent)**
2. **非结构化工程数据提取 (BOM Agent)**

---

### 1. CAD Agent (自然语言 -> CATIA VBA)
- **痛点**：传统汽车研发中，CATIA 二次开发门槛高，工程师难以快速编写 VBA 宏来完成重复建模。
- **方案**：利用 Python 调用 DeepSeek API，通过精心设计的 System Prompt（包含角色设定、格式强约束、模糊参数容错），将自然语言（如“画个圆柱”）转化为精准可用的 VBA 代码。
- **相关文件**：`cad_agent_demo.py` 及生成结果 `generated_cylinder.txt`。

### 2. BOM Agent (杂乱文本 -> 结构化 Excel)
- **痛点**：人工整理供应商邮件或会议记录中的 BOM 数据费时费力，且易出错。
- **方案**：构建“文本 -> LLM提取(JSON) -> Python清洗 -> CSV输出”的自动化管道。Prompt 中强约束了单位换算（kg转g）和缺失值处理。
- **工程鲁棒性优化**：在开发中发现新版 `pandas` 库在 Windows 环境下易触发安全策略拦截，为保证工具跨平台的高可用性，果断重构底层代码，采用 Python 原生 `csv` 模块替代，并解决了中文乱码问题。
- **相关文件**：`bom_agent_demo.py` 及生成结果 `BOM_Extracted.csv`。

---
*Note: 为了安全起见，代码中的 API Key 已作脱敏处理（需填入真实环境变量方可运行）。*
