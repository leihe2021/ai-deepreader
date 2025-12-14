#!/usr/bin/env python
"""AI DeepReader CLI"""

import click
import os
import sys
from typing import Optional

@click.group()
@click.version_option(version="1.0.0", prog_name="ai-deepreader")
def main():
    """AI DeepReader - PDF文献转公众号文章工具"""
    pass

@main.command()
@click.argument("pdf_path", type=click.Path(exists=True))
@click.option("--output", "-o", default="article.md", help="输出文件名")
@click.option("--max-pages", "-p", default=None, type=int, help="最大解析页数")
@click.option("--title-only", "-t", is_flag=True, help="只生成标题")
def generate(pdf_path: str, output: str, max_pages: Optional[int], title_only: bool):
    """生成公众号文章"""
    if not os.getenv("MINIMAX_API_KEY"):
        click.echo("[错误] 请设置MINIMAX_API_KEY环境变量", err=True)
        sys.exit(1)
    
    try:
        from .pdf_parser import pdf_to_text
        from .text_utils import clean_text
        from .agents.parser_agent import run_parser_agent
        from .agents.keyinfo_agent import run_keyinfo_agent
        from .agents.writer_agent import run_writer_agent
        
        click.echo(f"📄 开始处理PDF: {pdf_path}")
        click.echo("-" * 60)
        
        click.echo("[1/4] 解析PDF...")
        raw_text = pdf_to_text(pdf_path, max_pages=max_pages)
        cleaned_text = clean_text(raw_text)
        click.echo(f"  ✓ 提取文本: {len(cleaned_text)}字符")
        
        click.echo("[2/4] 文献解析...")
        basic_info = run_parser_agent(cleaned_text)
        click.echo("  ✓ 基本信息提取完成")
        
        if title_only:
            title_lines = [line for line in basic_info.split('\n') if '标题' in line or 'Title' in line]
            if title_lines:
                title = title_lines[0].split('：')[-1].split(':')[-1].strip()
                click.echo(f"\n[标题]\n{title}")
                with open(output, "w", encoding="utf-8") as f:
                    f.write(f"# {title}\n")
                click.echo(f"\n✓ 标题已保存到: {output}")
                return
        
        click.echo("[3/4] 关键信息提炼...")
        key_findings = run_keyinfo_agent(basic_info)
        click.echo("  ✓ 关键发现提炼完成")
        
        click.echo("[4/4] 生成文章...")
        article = run_writer_agent(key_findings, basic_info)
        click.echo("  ✓ 文章生成完成")
        
        with open(output, "w", encoding="utf-8") as f:
            f.write(article)
        
        click.echo("-" * 60)
        click.echo(f"✅ 处理完成！")
        click.echo(f"📝 文章已保存到: {output}")
        click.echo(f"📊 文章长度: {len(article)}字符")
        
    except Exception as e:
        click.echo(f"[错误] {e}", err=True)
        sys.exit(1)

@main.command()
def test():
    """测试API连接"""
    if not os.getenv("MINIMAX_API_KEY"):
        click.echo("[错误] 请设置MINIMAX_API_KEY环境变量", err=True)
        sys.exit(1)
    
    try:
        from .minimax_client import minimax_chat
        response = minimax_chat("你好，请回复'测试成功'", temperature=0.3, max_tokens=100)
        click.echo(f"✅ API连接正常")
        click.echo(f"响应: {response}")
    except Exception as e:
        click.echo(f"[错误] API连接失败: {e}", err=True)
        sys.exit(1)

@main.command()
@click.argument("pdf_path", type=click.Path(exists=True))
def info(pdf_path: str):
    """获取PDF文件信息"""
    try:
        from .pdf_parser import get_pdf_info
        info = get_pdf_info(pdf_path)
        click.echo(f"📄 PDF文件信息: {pdf_path}")
        click.echo("-" * 60)
        click.echo(f"页数: {info['page_count']}")
        click.echo(f"大小: {info['file_size'] / 1024 / 1024:.2f} MB")
        if info['metadata'].get('title'):
            click.echo(f"标题: {info['metadata']['title']}")
    except Exception as e:
        click.echo(f"[错误] 获取信息失败: {e}", err=True)
        sys.exit(1)

@main.command()
def version():
    """显示版本信息"""
    click.echo("AI DeepReader v1.0.0")
    click.echo("PDF文献 → 公众号文章 AI Agent系统")

if __name__ == "__main__":
    main()
