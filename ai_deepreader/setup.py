#!/usr/bin/env python
"""AI DeepReader setup.py"""

from setuptools import setup, find_packages
import os

def read_readme():
    readme_path = os.path.join(os.path.dirname(__file__), "..", "README.md")
    if os.path.exists(readme_path):
        with open(readme_path, "r", encoding="utf-8") as f:
            return f.read()
    return ""

setup(
    name="ai-deepreader",
    version="1.0.0",
    author="AI DeepReader Team",
    author_email="support@ai-deepreader.com",
    description="PDF文献 → 公众号文章 AI Agent系统",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/ai-deepreader/ai-deepreader",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[
        "requests>=2.25.0",
        "PyMuPDF>=1.23.0",
        "click>=8.0.0",
    ],
    extras_require={
        "dev": ["pytest>=6.0", "black>=21.0"],
        "test": ["pytest>=6.0"],
    },
    entry_points={
        "console_scripts": [
            "ai-deepreader=cli:main",
        ],
    },
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    keywords="pdf literature article ai agent minimax wechat",
)
