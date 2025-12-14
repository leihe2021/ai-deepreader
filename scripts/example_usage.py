#!/usr/bin/env python
"""
AI DeepReader 使用示例

演示如何使用Python API将PDF文献转换为公众号文章
"""

import os
from ai_deepreader import (
    pdf_to_text,
    clean_text,
    run_parser_agent,
    run_keyinfo_agent,
    run_writer_agent
)


def process_single_paper(pdf_path, output_path="article.md", max_pages=None):
    """
    处理单个PDF论文并生成公众号文章

    Args:
        pdf_path: PDF文件路径
        output_path: 输出文章文件路径
        max_pages: 最大解析页数（默认全部）
    """
    print("=" * 70)
    print(f"AI DeepReader - 处理PDF: {pdf_path}")
    print("=" * 70)

    try:
        # 1. 解析PDF
        print("\n[1/4] 解析PDF...")
        raw_text = pdf_to_text(pdf_path, max_pages=max_pages)
        cleaned_text = clean_text(raw_text)
        print(f"  ✓ 提取文本: {len(cleaned_text)} 字符")

        # 2. 文献解析
        print("\n[2/4] 文献解析...")
        basic_info = run_parser_agent(cleaned_text)
        print("  ✓ 基本信息提取完成")

        # 3. 关键信息提炼
        print("\n[3/4] 关键信息提炼...")
        key_findings = run_keyinfo_agent(basic_info)
        print("  ✓ 关键发现提炼完成")

        # 4. 文章生成
        print("\n[4/4] 生成文章...")
        article = run_writer_agent(key_findings, basic_info)
        print("  ✓ 文章生成完成")

        # 5. 保存文章
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(article)

        print("\n" + "=" * 70)
        print("✅ 处理完成！")
        print("=" * 70)
        print(f"📝 文章已保存到: {output_path}")
        print(f"📊 文章长度: {len(article)} 字符")
        print("\n" + article[:500] + "...")
        print("\n[提示] 完整文章请查看文件内容")

        return True

    except FileNotFoundError:
        print(f"\n❌ 错误: 文件不存在 - {pdf_path}")
        return False
    except ValueError as e:
        print(f"\n❌ 错误: 参数错误 - {e}")
        return False
    except RuntimeError as e:
        print(f"\n❌ 错误: 处理失败 - {e}")
        return False
    except Exception as e:
        print(f"\n❌ 错误: 未知错误 - {e}")
        import traceback
        traceback.print_exc()
        return False


def batch_process_papers(pdf_folder, output_folder, max_pages=None):
    """
    批量处理PDF论文

    Args:
        pdf_folder: PDF文件夹路径
        output_folder: 输出文件夹路径
        max_pages: 最大解析页数
    """
    print("=" * 70)
    print(f"批量处理模式")
    print("=" * 70)
    print(f"PDF文件夹: {pdf_folder}")
    print(f"输出文件夹: {output_folder}")

    # 创建输出文件夹
    os.makedirs(output_folder, exist_ok=True)

    # 获取所有PDF文件
    pdf_files = [f for f in os.listdir(pdf_folder) if f.endswith('.pdf')]

    if not pdf_files:
        print("\n❌ 错误: 文件夹中没有找到PDF文件")
        return

    print(f"\n找到 {len(pdf_files)} 个PDF文件")
    print("-" * 70)

    success_count = 0
    failed_count = 0

    for i, pdf_file in enumerate(pdf_files, 1):
        pdf_path = os.path.join(pdf_folder, pdf_file)
        output_name = pdf_file.replace('.pdf', '.md')
        output_path = os.path.join(output_folder, output_name)

        print(f"\n[{i}/{len(pdf_files)}] 正在处理: {pdf_file}")

        if process_single_paper(pdf_path, output_path, max_pages):
            success_count += 1
        else:
            failed_count += 1

    print("\n" + "=" * 70)
    print("批量处理完成！")
    print("=" * 70)
    print(f"✅ 成功: {success_count} 个")
    print(f"❌ 失败: {failed_count} 个")
    print(f"📁 输出文件夹: {output_folder}")


def main():
    """主函数"""
    import sys

    # 检查API Key
    if not os.getenv("MINIMAX_API_KEY"):
        print("❌ 错误: 请设置MINIMAX_API_KEY环境变量")
        print("  export MINIMAX_API_KEY='your_api_key'")
        sys.exit(1)

    # 示例1: 处理单个文件
    print("\n示例1: 处理单个PDF文件")
    print("-" * 70)

    # 可以修改这里的文件路径
    pdf_file = "sample_paper.pdf"
    if os.path.exists(pdf_file):
        process_single_paper(
            pdf_path=pdf_file,
            output_path="my_article.md",
            max_pages=5  # 只处理前5页作为测试
        )
    else:
        print(f"⚠️  示例文件 {pdf_file} 不存在，跳过示例1")

    # 示例2: 批量处理
    print("\n\n示例2: 批量处理（需要pdf_folder存在）")
    print("-" * 70)

    pdf_folder = "pdf_folder"
    if os.path.exists(pdf_folder):
        batch_process_papers(
            pdf_folder=pdf_folder,
            output_folder="output_folder",
            max_pages=10
        )
    else:
        print(f"⚠️  文件夹 {pdf_folder} 不存在，跳过示例2")

    print("\n" + "=" * 70)
    print("所有示例运行完成！")
    print("=" * 70)
    print("\n💡 提示:")
    print("  1. 修改示例中的文件路径来处理您的PDF")
    print("  2. 使用 batch_process_papers() 来批量处理多个文件")
    print("  3. 查看生成的article.md文件查看结果")


if __name__ == "__main__":
    main()
