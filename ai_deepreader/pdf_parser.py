import fitz
from typing import List, Optional
import os


def pdf_to_text(pdf_path: str, max_pages: Optional[int] = None) -> str:
    """
    将 PDF 文件转换为纯文本

    Args:
        pdf_path: PDF 文件路径
        max_pages: 最大解析页数（用于测试），None 表示解析全部

    Returns:
        提取的文本内容，包含页码标记

    Raises:
        FileNotFoundError: 当 PDF 文件不存在时
        ValueError: 当 PDF 文件损坏或无法打开时
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF 文件不存在: {pdf_path}")

    try:
        doc = fitz.open(pdf_path)
    except Exception as e:
        raise ValueError(f"无法打开 PDF 文件: {e}")

    pages = []
    total_pages = len(doc)

    # 限制解析页数（用于测试）
    pages_to_process = min(total_pages, max_pages) if max_pages else total_pages

    for i in range(pages_to_process):
        page = doc[i]
        text = page.get_text("text")
        # 清理文本：移除多余的空白字符
        text = text.strip()
        pages.append(f"\n--- Page {i+1}/{total_pages} ---\n{text}")

    doc.close()
    return "\n".join(pages)


def get_pdf_info(pdf_path: str) -> dict:
    """
    获取 PDF 文件的基本信息

    Args:
        pdf_path: PDF 文件路径

    Returns:
        包含 PDF 基本信息的字典
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF 文件不存在: {pdf_path}")

    doc = fitz.open(pdf_path)
    info = {
        "page_count": len(doc),
        "metadata": doc.metadata,
        "file_size": os.path.getsize(pdf_path)
    }
    doc.close()
    return info


def extract_text_by_pages(pdf_path: str, start_page: int = 0, end_page: Optional[int] = None) -> List[str]:
    """
    按页提取文本，返回页面列表

    Args:
        pdf_path: PDF 文件路径
        start_page: 起始页码（从0开始）
        end_page: 结束页码（不包含），None 表示到最后一页

    Returns:
        每页文本的列表
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF 文件不存在: {pdf_path}")

    doc = fitz.open(pdf_path)
    pages_text = []

    for i in range(start_page, end_page or len(doc)):
        if i >= len(doc):
            break
        page = doc[i]
        text = page.get_text("text").strip()
        pages_text.append(text)

    doc.close()
    return pages_text


if __name__ == "__main__":
    # 测试代码
    pdf_path = "Tumor cell-released kynurenine biases MEP.pdf"

    try:
        print("=" * 50)
        print("PDF 解析测试")
        print("=" * 50)

        # 获取 PDF 信息
        info = get_pdf_info(pdf_path)
        print(f"\nPDF 信息:")
        print(f"  页数: {info['page_count']}")
        print(f"  文件大小: {info['file_size'] / 1024:.2f} KB")

        # 解析前3页作为测试
        print(f"\n正在解析前3页...")
        text = pdf_to_text(pdf_path, max_pages=3)

        print(f"\n提取的文本长度: {len(text)} 字符")
        print(f"\n前 200 字符预览:")
        print("-" * 50)
        print(text[:200])
        print("-" * 50)

        print("\n[OK] PDF 解析完成！")

    except FileNotFoundError as e:
        print(f"\n[X] 文件错误: {e}")
    except ValueError as e:
        print(f"\n[X] 解析错误: {e}")
    except Exception as e:
        print(f"\n[X] 未知错误: {e}")
