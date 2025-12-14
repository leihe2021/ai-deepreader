"""
文本处理工具模块

提供各种文本预处理和格式化功能，包括：
- 文本截断（按字符数或token数）
- 文本清理（移除多余空白、特殊字符）
- 文本分段策略
"""

import re
from typing import Optional, List, Tuple
import math


def trim_text(text: str, max_chars: Optional[int] = None, max_tokens: Optional[int] = None) -> str:
    """
    截断文本到指定长度

    Args:
        text: 输入文本
        max_chars: 最大字符数（近似于token数）
        max_tokens: 最大token数（默认按1 token ≈ 4字符计算）

    Returns:
        截断后的文本

    Note:
        如果同时指定了 max_chars 和 max_tokens，优先使用 max_chars
    """
    if not text:
        return ""

    # 估算token数（粗略估算：1 token ≈ 4字符，包括空格）
    estimated_tokens = len(text) / 4

    # 计算最大允许长度
    if max_chars:
        limit = max_chars
    elif max_tokens:
        limit = int(max_tokens * 4)  # 4字符 ≈ 1 token
    else:
        return text

    # 如果文本长度已满足要求，直接返回
    if len(text) <= limit:
        return text

    # 截断并尝试在句号处结束
    truncated = text[:limit]

    # 尝试在最后一个句号、问号或感叹号处截断
    for punct in ['。', '！', '？', '.', '!', '?']:
        last_punct = truncated.rfind(punct)
        if last_punct > limit * 0.8:  # 如果标点符号在80%之后的位置
            truncated = truncated[:last_punct + 1]
            break

    # 如果仍然超过限制，在空格处截断
    if len(truncated) > limit:
        last_space = truncated.rfind(' ')
        if last_space > limit * 0.8:
            truncated = truncated[:last_space]

    return truncated.strip()


def clean_text(text: str) -> str:
    """
    清理文本：移除多余的空白字符和特殊字符

    Args:
        text: 输入文本

    Returns:
        清理后的文本
    """
    if not text:
        return ""

    # 移除多余的换行符（保留段落分隔）
    text = re.sub(r'\n\s*\n\s*\n+', '\n\n', text)

    # 移除行首行尾空白
    lines = [line.strip() for line in text.split('\n')]

    # 移除完全空白的行
    lines = [line for line in lines if line]

    # 重新组合
    cleaned_text = '\n'.join(lines)

    # 移除重复的空格
    cleaned_text = re.sub(r' +', ' ', cleaned_text)

    return cleaned_text


def split_text_into_chunks(text: str, max_chars: int = 4000, overlap: int = 200) -> List[str]:
    """
    将长文本分割成重叠的块

    Args:
        text: 输入文本
        max_chars: 每块的最大字符数
        overlap: 块之间的重叠字符数

    Returns:
        文本块列表
    """
    if not text or len(text) <= max_chars:
        return [text]

    chunks = []
    start = 0
    text_len = len(text)

    while start < text_len:
        end = start + max_chars

        # 如果不是最后一块，尝试在句号处结束
        if end < text_len:
            for punct in ['。', '！', '？', '.', '!', '?']:
                punct_pos = text.rfind(punct, start, end)
                if punct_pos > start + max_chars * 0.8:
                    end = punct_pos + 1
                    break

        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)

        # 移动起始位置（包含重叠）
        start = end - overlap

        # 避免无限循环
        if start >= text_len:
            break
        if start <= chunks[-1].find('\n'):  # 如果没有实际移动
            start = min(end, text_len)

    return chunks


def extract_key_info(text: str) -> dict:
    """
    从文本中提取关键信息（标题、作者等）

    Args:
        text: 输入文本

    Returns:
        包含关键信息的字典
    """
    info = {
        "title": "",
        "authors": [],
        "abstract": "",
        "keywords": []
    }

    # 提取标题（通常在前几行）
    lines = text.split('\n')[:10]
    for line in lines:
        line = line.strip()
        if len(line) > 10 and len(line) < 200 and not line.startswith('---'):
            # 检查是否符合标题特征
            if not any(char in line for char in ['。', '！', '？', '.', '!', '?', 'Abstract', 'ABSTRACT']):
                info["title"] = line
                break

    return info


def format_text_for_ai(text: str, instruction: str = "") -> str:
    """
    为AI模型格式化文本

    Args:
        text: 输入文本
        instruction: 额外的指令说明

    Returns:
        格式化后的文本
    """
    if instruction:
        formatted = f"{instruction}\n\n{text}"
    else:
        formatted = text

    # 确保文本不是太长
    formatted = trim_text(formatted, max_chars=15000)

    return formatted


def estimate_tokens(text: str) -> int:
    """
    估算文本的token数

    Args:
        text: 输入文本

    Returns:
        估算的token数
    """
    # 中英文token估算：
    # 英文：1 token ≈ 4字符
    # 中文：1 token ≈ 1.5字符
    # 这里采用简化估算：1 token ≈ 2.5字符
    return math.ceil(len(text) / 2.5)


if __name__ == "__main__":
    # 测试代码
    test_text = """
    这是一个测试文本，用于验证text_utils模块的功能。
    我们将测试文本截断、清理、分块等功能。
    """

    print("=" * 50)
    print("text_utils 测试")
    print("=" * 50)

    # 测试截断
    print("\n1. 截断测试:")
    print(f"原文长度: {len(test_text)}")
    print(f"截断后: {trim_text(test_text, max_chars=50)}")

    # 测试清理
    dirty_text = "  这是一个   有多余  空白   的文本\n\n\n"
    print(f"\n2. 清理测试:")
    print(f"原文: {repr(dirty_text)}")
    print(f"清理后: {repr(clean_text(dirty_text))}")

    # 测试分块
    long_text = "这是第1段。" * 500
    chunks = split_text_into_chunks(long_text, max_chars=100, overlap=20)
    print(f"\n3. 分块测试:")
    print(f"原文长度: {len(long_text)}")
    print(f"分块数量: {len(chunks)}")
    print(f"每块长度: {[len(c) for c in chunks[:3]]}")

    print("\n[OK] text_utils 测试完成！")
