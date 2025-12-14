"""
ai_deepreader - PDF文献 → 公众号文章 AI Agent系统

将学术论文PDF转化为适合公众号阅读的优质文章，基于MiniMax-M2模型的多Agent系统。

主要模块:
- minimax_client: MiniMax API客户端
- pdf_parser: PDF解析模块
- text_utils: 文本处理工具
- agents: AI Agent模块包
"""

__version__ = "1.0.0"
__author__ = "AI DeepReader Team"
__email__ = "support@ai-deepreader.com"
__description__ = "PDF文献 → 公众号文章 AI Agent系统"

# 导入主要类和函数
from .minimax_client import minimax_chat
from .pdf_parser import pdf_to_text, get_pdf_info, extract_text_by_pages
from .text_utils import trim_text, clean_text, split_text_into_chunks

# 导入Agent模块
from .agents import (
    run_parser_agent,
    run_keyinfo_agent,
    run_writer_agent
)

# 定义公共API
__all__ = [
    # API客户端
    "minimax_chat",
    # PDF解析
    "pdf_to_text",
    "get_pdf_info",
    "extract_text_by_pages",
    # 文本处理
    "trim_text",
    "clean_text",
    "split_text_into_chunks",
    # AI Agent
    "run_parser_agent",
    "run_keyinfo_agent",
    "run_writer_agent",
]

# 版本信息
VERSION_INFO = {
    "version": __version__,
    "author": __author__,
    "description": __description__
}


def get_version():
    """获取版本信息"""
    return __version__


def get_info():
    """获取包信息"""
    return VERSION_INFO
