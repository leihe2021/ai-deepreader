"""
Parser Agent - 文献解析助手

负责从PDF解析的文本中提取文献的基本信息
"""

from typing import Optional
from ..minimax_client import minimax_chat
from ..text_utils import trim_text, format_text_for_ai

# Prompt模板
PROMPT_TEMPLATE = """
你是一名专业的科研文献解析助手。从PDF文献解析文本中提取准确的基本信息。

【PDF解析文本】
{paper_text}

## 输出格式

### 基本信息
- 标题：
- 期刊与年份：
- DOI：
- 作者（如有）：

### 研究设计
- 研究类型：
- 研究对象或模型：
- 研究方法：

### 主要结果（最多3条，按重要性排序）
1.
2.
3.

### 关键发现
- 最重要的科学发现：
- 临床或应用价值（如有）：
"""

def run_parser_agent(paper_text: str, max_chars: Optional[int] = 4000) -> str:
    """运行Parser Agent，提取文献基本信息"""
    if not paper_text or not paper_text.strip():
        raise ValueError("输入文本不能为空")

    processed_text = trim_text(paper_text, max_chars=max_chars)
    formatted_text = format_text_for_ai(
        processed_text,
        instruction="这是一篇学术论文的PDF解析文本，请提取以下基本信息："
    )

    prompt = PROMPT_TEMPLATE.format(paper_text=formatted_text)

    try:
        response = minimax_chat(
            prompt=prompt,
            temperature=0.3,
            max_tokens=1000
        )
        return response
    except Exception as e:
        raise RuntimeError(f"Parser Agent执行失败: {e}")
