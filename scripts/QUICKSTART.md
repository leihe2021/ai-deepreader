# 快速开始指南

## 🚀 5分钟上手AI DeepReader

### 步骤1: 安装

```bash
pip install ai-deepreader
```

### 步骤2: 设置API Key

```bash
export MINIMAX_API_KEY="your_minimax_api_key"
```

### 步骤3: 命令行快速使用

```bash
# 生成完整文章
ai-deepreader generate paper.pdf

# 只生成标题
ai-deepreader generate paper.pdf --title-only

# 限制页数
ai-deepreader generate paper.pdf -p 5
```

### 步骤4: Python API使用

```python
from ai_deepreader import pdf_to_text, run_parser_agent, run_keyinfo_agent, run_writer_agent

# 解析PDF
text = pdf_to_text("paper.pdf", max_pages=5)

# 运行Agent流程
basic_info = run_parser_agent(text)
key_findings = run_keyinfo_agent(basic_info)
article = run_writer_agent(key_findings, basic_info)

# 保存文章
with open("article.md", "w", encoding="utf-8") as f:
    f.write(article)

print("文章生成完成！")
```

## 📁 项目结构

安装后的包结构：

```
ai_deepreader/
├── __init__.py           # 包初始化，导出主要API
├── minimax_client.py     # MiniMax API客户端
├── pdf_parser.py         # PDF解析模块
├── text_utils.py         # 文本处理工具
├── agents/               # AI Agent模块
│   ├── __init__.py
│   ├── parser_agent.py   # 文献解析Agent
│   ├── keyinfo_agent.py  # 关键信息Agent
│   └── writer_agent.py   # 写作Agent
└── cli.py                # 命令行工具
```

## 💡 常用命令

### 命令行工具

| 命令 | 描述 | 示例 |
|------|------|------|
| `ai-deepreader generate` | 生成完整文章 | `ai-deepreader generate paper.pdf -o article.md -p 10` |
| `ai-deepreader test` | 测试API连接 | `ai-deepreader test` |
| `ai-deepreader info` | 查看PDF信息 | `ai-deepreader info paper.pdf` |
| `ai-deepreader version` | 显示版本 | `ai-deepreader version` |

### Python API

| 函数 | 描述 | 示例 |
|------|------|------|
| `pdf_to_text()` | 解析PDF | `text = pdf_to_text("paper.pdf")` |
| `run_parser_agent()` | 文献解析 | `info = run_parser_agent(text)` |
| `run_keyinfo_agent()` | 关键信息提炼 | `findings = run_keyinfo_agent(info)` |
| `run_writer_agent()` | 生成文章 | `article = run_writer_agent(findings)` |

## 🔧 故障排除

### 问题1: ModuleNotFoundError

**错误**: `ModuleNotFoundError: No module named 'ai_deepreader'`

**解决**: 确保已正确安装
```bash
pip install ai-deepreader
```

### 问题2: API Key错误

**错误**: `[错误] 请设置MINIMAX_API_KEY环境变量`

**解决**: 设置环境变量
```bash
export MINIMAX_API_KEY="your_api_key"
```

### 问题3: PDF解析失败

**错误**: PDF文件无法解析

**解决**:
1. 检查文件是否存在
2. 检查PDF是否损坏
3. 尝试限制页数: `ai-deepreader generate paper.pdf -p 5`

## 📚 更多资源

- [完整文档](README.md)
- [示例代码](example_usage.py)
- [API参考](README.md#api参考)
- [故障排除](README.md#故障排除)

## 🎯 下一步

1. 查看[完整文档](README.md)了解更多功能
2. 运行[示例代码](example_usage.py)学习使用方法
3. 根据需要自定义配置和参数

---

**需要帮助？** 查看 [README.md](README.md) 或提交 [GitHub Issue](https://github.com/ai-deepreader/ai-deepreader/issues)
