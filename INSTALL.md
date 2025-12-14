# AI DeepReader 安装指南

## 📦 方式一：一键安装脚本（推荐）

### Linux/macOS

```bash
# 下载安装脚本
curl -O https://raw.githubusercontent.com/ai-deepreader/ai-deepreader/main/install.sh

# 运行安装脚本
chmod +x install.sh
./install.sh
```

### Windows

```cmd
# 使用Git Bash
bash install.sh
```

## 📦 方式二：手动安装

### 1. 安装Python包

```bash
# 安装稳定版本
pip install ai-deepreader

# 或从源码安装
pip install git+https://github.com/ai-deepreader/ai-deepreader.git
```

### 2. 验证安装

```bash
# 检查版本
ai-deepreader version

# 测试API连接
ai-deepreader test
```

## 🔧 源码安装（开发版）

```bash
# 克隆仓库
git clone https://github.com/ai-deepreader/ai-deepreader.git
cd ai-deepreader

# 安装依赖
pip install -r requirements.txt

# 安装包（开发模式）
pip install -e .

# 运行测试
python scripts/test_all.py
```

## 🐍 环境要求

- **Python**: 3.8 或更高版本
- **操作系统**: Windows, macOS, Linux
- **内存**: 推荐 4GB 以上
- **网络**: 需要访问 MiniMax API

### 检查Python版本

```bash
python --version
# 或
python3 --version
```

如果版本低于3.8，请升级Python。

## 📋 依赖列表

安装时会自动安装以下依赖：

- **requests** (>=2.25.0) - HTTP客户端
- **PyMuPDF** (>=1.23.0) - PDF处理
- **click** (>=8.0.0) - 命令行工具

### 可选依赖

```bash
# 开发依赖
pip install ai-deepreader[dev]

# 测试依赖
pip install ai-deepreader[test]
```

## ⚙️ 配置

### 环境变量

```bash
# 设置API Key（必需）
export MINIMAX_API_KEY="your_minimax_api_key"

# 可选配置
export AI_DEEPRADER_MAX_PAGES=10
export AI_DEEPRADER_OUTPUT_DIR=./output
```

### 配置文件

创建 `~/.ai_deepreader/config.yaml`:

```yaml
defaults:
  max_pages: null
  output_format: markdown
  temperature: 0.3
  max_tokens: 1500

pdf:
  extract_images: false
  extract_tables: false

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

## 🚀 安装后测试

### 1. 测试命令

```bash
# 测试安装
ai-deepreader version

# 测试API连接
ai-deepreader test

# 查看帮助
ai-deepreader --help
```

### 2. 测试PDF处理

```bash
# 使用示例PDF
ai-deepreader generate sample_paper.pdf

# 查看PDF信息
ai-deepreader info sample_paper.pdf
```

### 3. Python API测试

```python
from ai_deepreader import pdf_to_text, get_info

# 测试导入
print(get_info())

# 测试PDF解析
text = pdf_to_text("sample_paper.pdf", max_pages=1)
print(f"提取文本长度: {len(text)}")
```

## 🔍 故障排除

### 常见问题

#### 1. pip安装失败

**错误**: `pip: command not found`

**解决**: 安装pip
```bash
# Ubuntu/Debian
sudo apt install python3-pip

# CentOS/RHEL
sudo yum install python3-pip

# macOS
brew install python3
```

#### 2. 权限错误

**错误**: `Permission denied`

**解决**: 使用用户安装
```bash
pip install --user ai-deepreader
```

#### 3. 虚拟环境问题

**错误**: 包冲突或版本问题

**解决**: 创建独立虚拟环境
```bash
python -m venv ai_deepreader_env
source ai_deepreader_env/bin/activate  # Linux/macOS
# 或
ai_deepreader_env\Scripts\activate  # Windows

pip install ai-deepreader
```

#### 4. 依赖冲突

**错误**: `ERROR: Cannot install xxx`

**解决**: 升级pip和setuptools
```bash
pip install --upgrade pip setuptools
```

### 卸载

```bash
# 卸载包
pip uninstall ai-deepreader

# 清理缓存
pip cache purge
```

## 📚 其他安装方式

### 使用conda

```bash
# 创建conda环境
conda create -n ai_deepreader python=3.10
conda activate ai_deepreader

# 安装包
pip install ai-deepreader
```

### 使用poetry

```bash
# 安装poetry
curl -sSL https://install.python-poetry.org | python3 -

# 安装依赖
poetry install

# 激活环境
poetry shell
```

## 🔄 更新

```bash
# 更新到最新版本
pip install --upgrade ai-deepreader

# 查看当前版本
ai-deepreader version
```

## 📦 构建分发包

```bash
# 构建源码包
python setup.py sdist

# 构建wheel包
python setup.py bdist_wheel

# 上传到PyPI（需要权限）
twine upload dist/*
```

## 💡 提示

1. **推荐使用虚拟环境** - 避免包冲突
2. **定期更新** - 获取最新功能和安全修复
3. **检查API Key** - 确保正确设置环境变量
4. **测试安装** - 安装后运行测试确保正常工作

---

**需要帮助？** 查看 [README.md](README.md) 或提交 [GitHub Issue](https://github.com/ai-deepreader/ai-deepreader/issues)
