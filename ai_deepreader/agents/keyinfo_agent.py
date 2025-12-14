"""
KeyInfo Agent - 关键信息提取助手

负责从Parser Agent的输出中提炼核心科学价值
"""

from typing import Optional
from ..minimax_client import minimax_chat
from ..text_utils import trim_text, format_text_for_ai

# Prompt模板
PROMPT_TEMPLATE = """
你是一名资深的科研审稿专家和科学传播者。从文献解析结果中提炼出最核心的科学价值。

【文献解析结果】
{parsed_text}

## 输出格式

### 核心科学问题
- 研究试图解决的根本问题：
- 为什么这个问题重要：

### 最关键发现（按重要性排序，最多3条）
1. **发现内容**：[简洁描述]
   - **创新点**：[与现有研究的差异]
   - **意义**：[对领域的影响]

2. **发现内容**：[简洁描述]
   - **创新点**：[与现有研究的差异]
   - **意义**：[对领域的影响]

3. **发现内容**：[简洁描述]
   - **创新点**：[与现有研究的差异]
   - **意义**：[对领域的影响]

### 科学意义与影响
- **对学科领域的贡献**：
- **对临床或产业的潜在影响**：
"""

def run_keyinfo_agent(parsed_text: str, max_chars: Optional[int] = 6000) -> str:
    """运行KeyInfo Agent，提炼关键科学信息"""
    if not parsed_text or not parsed_text.strip():
        raise ValueError("输入文本不能为空")

    processed_text = trim_text(parsed_text, max_chars=max_chars)
    formatted_text = format_text_for_ai(
        processed_text,
        instruction="请从以下文献解析结果中提炼核心科学价值："
    )

    prompt = PROMPT_TEMPLATE.format(parsed_text=formatted_text)

    try:
        response = minimax_chat(
            prompt=prompt,
            temperature=0.3,
            max_tokens=1200
        )
        return response
    except Exception as e:
        raise RuntimeError(f"KeyInfo Agent执行失败: {e}")
