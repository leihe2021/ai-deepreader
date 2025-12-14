# AI DeepReader - PDF文献 → 公众号文章 AI Agent系统

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.0.0-orange.svg)](setup.py)

将学术论文PDF转化为适合公众号阅读的优质文章，基于MiniMax-M2模型的多Agent系统。

## ✨ 功能特性

- **📄 PDF解析**: 快速提取PDF文本内容，支持页数限制
- **🔍 智能解析**: 自动提取文献基本信息（标题、期刊、DOI等）
- **💡 价值提炼**: 提炼核心科学发现和创新点
- **📝 文章生成**: 生成1500-2000字的优质公众号文章
- **🎯 通俗易懂**: 将复杂科学概念转化为大众可理解的语言
- **⚡ 简单易用**: 支持pip安装，提供命令行工具和Python API

## 📦 安装

### 方式一：pip安装（推荐）

```bash
# 安装稳定版本
pip install ai-deepreader

# 安装最新版本
pip install git+https://github.com/ai-deepreader/ai-deepreader.git
```

### 方式二：本地安装

```bash
# 克隆仓库
git clone https://github.com/ai-deepreader/ai-deepreader.git
cd ai-deepreader

# 安装依赖
pip install -r requirements.txt

# 安装包
pip install -e .
```

### 环境要求

- Python 3.8+
- MiniMax API Key
- 依赖包：requests, PyMuPDF, click

## 🚀 快速开始

### 1. 设置API Key

```bash
# Linux/macOS
export MINIMAX_API_KEY="your_minimax_api_key"

# Windows (CMD)
set MINIMAX_API_KEY=your_minimax_api_key

# Windows (PowerShell)
$env:MINIMAX_API_KEY="your_minimax_api_key"
```

### 2. 命令行使用

```bash
# 生成完整文章
ai-deepreader generate paper.pdf --output article.md

# 只生成标题
ai-deepreader generate paper.pdf --title-only

# 限制解析页数
ai-deepreader generate paper.pdf --max-pages 5

# 测试API连接
ai-deepreader test

# 查看PDF信息
ai-deepreader info paper.pdf
```

### 3. Python API使用

```python
from ai_deepreader import (
    pdf_to_text,
    run_parser_agent,
    run_keyinfo_agent,
    run_writer_agent,
    clean_text
)

# 1. 解析PDF
text = pdf_to_text("paper.pdf", max_pages=5)
cleaned_text = clean_text(text)

# 2. 运行Agent流程
basic_info = run_parser_agent(cleaned_text)
key_findings = run_keyinfo_agent(basic_info)
article = run_writer_agent(key_findings, basic_info)

# 3. 保存文章
with open("article.md", "w", encoding="utf-8") as f:
    f.write(article)

print("文章生成完成！")
```

## 📖 详细使用说明

### 命令行工具

#### generate 命令

```bash
ai-deepreader generate [PDF_PATH] [OPTIONS]

参数:
  PDF_PATH                  PDF文件路径

选项:
  --output, -o OUTPUT       输出文件名 (默认: article.md)
  --max-pages, -p PAGES     最大解析页数 (默认: 全部)
  --title-only, -t          只生成标题
  --help                    显示帮助信息
```

**示例**:
```bash
# 基本用法
ai-deepreader generate research_paper.pdf

# 指定输出文件和页数
ai-deepreader generate research_paper.pdf -o my_article.md -p 10

# 只生成标题
ai-deepreader generate research_paper.pdf -t
```

#### 其他命令

```bash
# 测试API连接
ai-deepreader test

# 查看PDF文件信息
ai-deepreader info paper.pdf

# 显示版本信息
ai-deepreader version
```

### Python API

#### 核心函数

##### PDF解析
```python
from ai_deepreader import pdf_to_text, get_pdf_info

# 解析PDF（可指定最大页数）
text = pdf_to_text("paper.pdf", max_pages=5)

# 获取PDF基本信息
info = get_pdf_info("paper.pdf")
print(f"页数: {info['page_count']}")
print(f"大小: {info['file_size'] / 1024 / 1024:.2f} MB")
```

##### 文本处理
```python
from ai_deepreader import clean_text, trim_text

# 清理文本
cleaned = clean_text(raw_text)

# 截断文本（避免token超限）
truncated = trim_text(text, max_chars=2000)
```

##### AI Agent
```python
from ai_deepreader import (
    run_parser_agent,
    run_keyinfo_agent,
    run_writer_agent
)

# 文献解析
basic_info = run_parser_agent(text)

# 关键信息提炼
key_findings = run_keyinfo_agent(basic_info)

# 文章生成
article = run_writer_agent(key_findings, basic_info)
```

#### 完整示例

```python
#!/usr/bin/env python
"""
完整的使用示例
"""

from ai_deepreader import (
    pdf_to_text,
    clean_text,
    run_parser_agent,
    run_keyinfo_agent,
    run_writer_agent
)

def process_paper(pdf_path, output_path="article.md", max_pages=None):
    """处理PDF论文并生成文章"""
    try:
        # 1. 解析PDF
        print("正在解析PDF...")
        raw_text = pdf_to_text(pdf_path, max_pages=max_pages)
        cleaned_text = clean_text(raw_text)
        print(f"✓ 提取文本: {len(cleaned_text)}字符")

        # 2. 文献解析
        print("正在进行文献解析...")
        basic_info = run_parser_agent(cleaned_text)
        print("✓ 基本信息提取完成")

        # 3. 关键信息提炼
        print("正在提炼关键信息...")
        key_findings = run_keyinfo_agent(basic_info)
        print("✓ 关键发现提炼完成")

        # 4. 文章生成
        print("正在生成文章...")
        article = run_writer_agent(key_findings, basic_info)
        print("✓ 文章生成完成")

        # 5. 保存文章
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(article)

        print(f"\n✅ 处理完成！文章已保存到: {output_path}")
        print(f"📊 文章长度: {len(article)}字符")

        return True

    except Exception as e:
        print(f"\n❌ 处理失败: {e}")
        return False

if __name__ == "__main__":
    # 使用示例
    success = process_paper(
        pdf_path="research_paper.pdf",
        output_path="my_article.md",
        max_pages=10
    )

    if success:
        print("\n🎉 成功生成公众号文章！")
    else:
        print("\n😞 处理失败，请检查错误信息")
```

### 高级用法

#### 自定义文本处理

```python
from ai_deepreader import pdf_to_text, trim_text, split_text_into_chunks

# 处理长文档
text = pdf_to_text("long_paper.pdf")

# 分块处理（每块4000字符，重叠200字符）
chunks = split_text_into_chunks(text, max_chars=4000, overlap=200)

# 逐块处理
for i, chunk in enumerate(chunks):
    print(f"处理第 {i+1}/{len(chunks)} 块")
    # ... 进行处理
```

#### 批量处理

```python
import os
from ai_deepreader import pdf_to_text, run_parser_agent

def batch_process(pdf_folder, output_folder):
    """批量处理PDF文件夹"""
    os.makedirs(output_folder, exist_ok=True)

    for pdf_file in os.listdir(pdf_folder):
        if pdf_file.endswith('.pdf'):
            pdf_path = os.path.join(pdf_folder, pdf_file)
            output_path = os.path.join(output_folder, pdf_file.replace('.pdf', '.txt'))

            try:
                text = pdf_to_text(pdf_path)
                info = run_parser_agent(text)

                with open(output_path, "w", encoding="utf-8") as f:
                    f.write(info)

                print(f"✓ 处理完成: {pdf_file}")

            except Exception as e:
                print(f"✗ 处理失败: {pdf_file} - {e}")

# 使用
batch_process("pdf_folder", "output_folder")
```

## 🔧 配置说明

### 环境变量

- `MINIMAX_API_KEY`: MiniMax API密钥（必需）

### 配置文件

可以创建 `~/.ai_deepreader/config.yaml` 进行配置：

```yaml
# 默认配置
defaults:
  max_pages: null          # 默认解析所有页
  output_format: markdown  # 输出格式
  temperature: 0.3         # AI生成温度
  max_tokens: 1500         # 最大token数

# PDF解析配置
pdf:
  extract_images: false    # 是否提取图片
  extract_tables: false    # 是否提取表格
  page_range: null         # 页码范围，如 "1-10"

# Agent配置
agents:
  parser:
    max_chars: 4000
    temperature: 0.3
    max_tokens: 1000

  keyinfo:
    max_chars: 6000
    temperature: 0.3
    max_tokens: 1200

  writer:
    max_chars: 8000
    temperature: 0.5
    max_tokens: 2000
```

## 📊 处理流程

```
PDF文件
    ↓
[PDF解析] → 文本提取 & 清理
    ↓
[Parser Agent] → 基本信息提取
    ↓
[KeyInfo Agent] → 核心价值提炼
    ↓
[Writer Agent] → 公众号文章生成
    ↓
Markdown文章
```

## 🎯 输出示例

生成的公众号文章包含：

1. **标题方案**
   - 问题导向型
   - 发现导向型
   - 应用导向型

2. **文章结构**
   - 引言（100-150字）
   - 研究背景（200-300字）
   - 主要发现（400-500字）
   - 科学意义（200-250字）
   - 实际应用（200-250字）
   - 结语（80-100字）

3. **格式特点**
   - 适合手机阅读的段落长度
   - 重要概念加粗标注
   - 适度的emoji使用
   - 通俗易懂的语言

## 🔍 故障排除

### 常见问题

#### 1. API Key错误
```bash
# 错误信息
[错误] 请设置MINIMAX_API_KEY环境变量

# 解决
export MINIMAX_API_KEY="your_api_key"
```

#### 2. PDF解析失败
```bash
# 可能原因
- PDF文件损坏
- PDF文件加密
- 文件路径错误

# 解决
# 1. 检查文件是否存在
ls -la paper.pdf

# 2. 检查PDF是否损坏
pdfinfo paper.pdf

# 3. 查看详细错误
ai-deepreader info paper.pdf
```

#### 3. Agent处理失败
```bash
# 可能原因
- 文本太长
- 网络连接问题
- API配额不足

# 解决
# 1. 限制页数
ai-deepreader generate paper.pdf -p 5

# 2. 检查网络
ping api.minimax.chat

# 3. 查看API配额
ai-deepreader test
```

### 调试模式

```python
import logging
logging.basicConfig(level=logging.DEBUG)

# 现在会显示详细的调试信息
from ai_deepreader import run_parser_agent
result = run_parser_agent(text)
```

## 📚 API参考

### 主要函数

#### `pdf_to_text(pdf_path, max_pages=None)`
- **功能**: 解析PDF文件
- **参数**:
  - `pdf_path`: PDF文件路径
  - `max_pages`: 最大解析页数（可选）
- **返回**: 提取的文本内容

#### `run_parser_agent(paper_text, max_chars=4000)`
- **功能**: 文献基本信息提取
- **参数**:
  - `paper_text`: PDF解析文本
  - `max_chars`: 最大字符数
- **返回**: 基本信息（Markdown格式）

#### `run_keyinfo_agent(parsed_text, max_chars=6000)`
- **功能**: 关键科学信息提炼
- **参数**:
  - `parsed_text`: Parser Agent输出
  - `max_chars`: 最大字符数
- **返回**: 关键发现（Markdown格式）

#### `run_writer_agent(key_findings, basic_info="", max_chars=8000)`
- **功能**: 生成公众号文章
- **参数**:
  - `key_findings`: KeyInfo Agent输出
  - `basic_info`: Parser Agent输出（可选）
  - `max_chars`: 最大字符数
- **返回**: 完整文章（Markdown格式）

### 文本处理函数

#### `clean_text(text)`
清理文本，移除多余空白字符

#### `trim_text(text, max_chars=None, max_tokens=None)`
智能截断文本

#### `split_text_into_chunks(text, max_chars=4000, overlap=200)`
长文本分块处理

## 🤝 贡献

欢迎贡献代码！

1. Fork 项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

### 开发环境设置

```bash
# 克隆仓库
git clone https://github.com/your-username/ai-deepreader.git
cd ai-deepreader

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/macOS
# 或
venv\Scripts\activate  # Windows

# 安装开发依赖
pip install -e ".[dev]"

# 运行测试
pytest tests/

# 代码格式化
black ai_deepreader/
flake8 ai_deepreader/
```

## 📄 许可证

本项目基于 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 🙏 致谢

- [MiniMax](https://www.minimaxi.com/) - 提供强大的AI模型
- [PyMuPDF](https://pymupdf.readthedocs.io/) - PDF处理库
- [Click](https://click.palletsprojects.com/) - 命令行工具框架

## 📞 支持

- 📧 邮箱: support@ai-deepreader.com
- 🐛 问题反馈: [GitHub Issues](https://github.com/ai-deepreader/ai-deepreader/issues)
- 📖 文档: [在线文档](https://ai-deepreader.readthedocs.io/)

---

**AI DeepReader v1.0.0** | 让科研更易传播 🚀
