"""
Writer Agent - 公众号文章生成助手

负责将科学文献信息转化为适合公众号阅读的文章
"""

from typing import Optional
from ..minimax_client import minimax_chat
from ..text_utils import trim_text, format_text_for_ai

# Prompt模板
PROMPT_TEMPLATE = """
你是一名专业的科学传播者，将前沿科研论文转化为适合公众号阅读的优质内容。

【文献基本信息】
{basic_info}

【关键科学发现】
{key_findings}

## 文章结构要求

### 标题（3种方案）
- 方案A：问题导向型
- 方案B：发现导向型  
- 方案C：应用导向型

### 引言（100-150字）
用生活化的场景或现象引入，引出研究要解决的问题

### 研究背景（200-300字）
简明扼要介绍相关科学背景，解释为什么这个问题重要

### 主要发现（400-500字）
用通俗语言解释核心发现，避免过多专业术语

### 科学意义（200-250字）
阐述研究的创新点，对科学认知的贡献

### 实际应用（200-250字）
可能的临床应用，对患者和医疗的潜在价值

### 结语（80-100字）
总结要点，展望未来

## 写作要求
- 总字数控制在1500-2000字
- 多使用短句，每段不超过100字
- 适当使用emoji增加可读性
- 重要概念用**粗体**标注
- 语言生动但不浮夸
"""

def run_writer_agent(key_findings: str, basic_info: str = "", max_chars: Optional[int] = 8000) -> str:
    """运行Writer Agent，生成公众号文章"""
    if not key_findings or not key_findings.strip():
        raise ValueError("关键信息不能为空")

    processed_key_info = trim_text(key_findings, max_chars=max_chars)
    processed_basic_info = trim_text(basic_info, max_chars=2000) if basic_info else ""

    formatted_key_info = format_text_for_ai(
        processed_key_info,
        instruction="请基于以下关键科学发现撰写公众号文章："
    )

    formatted_basic_info = format_text_for_ai(
        processed_basic_info,
        instruction="文献基本信息："
    ) if basic_info else ""

    prompt = PROMPT_TEMPLATE.format(
        key_findings=formatted_key_info,
        basic_info=formatted_basic_info
    )

    try:
        response = minimax_chat(
            prompt=prompt,
            temperature=0.5,
            max_tokens=2000
        )
        return response
    except Exception as e:
        raise RuntimeError(f"Writer Agent执行失败: {e}")
