# PDF 目录提取工具

一个用于提取 PDF 文件目录（书签）结构的 Python 工具。

## 功能特点

- 自动提取 PDF 文件中的书签目录
- 支持多层级目录结构
- 支持批量处理多个 PDF 文件
- 自动生成带页码的目录文本文件

## 安装依赖

### 方法一：使用 pip 安装

```bash
pip install PyMuPDF
```

### 方法二：升级安装

如果安装失败，尝试强制重新安装：

```bash
pip install --force-reinstall PyMuPDF
```

## 使用方法

### 方式一：命令行运行

```bash
# 提取单个 PDF 文件的目录
python extract_toc.py your_file.pdf

# 指定输出文件
python extract_toc.py your_file.pdf -o output.txt

# 批量处理多个 PDF 文件
python extract_toc.py file1.pdf file2.pdf file3.pdf
```

### 方式二：拖拽运行

直接将 PDF 文件拖拽到 `extract_toc.py`（或 `extract_toc.exe`）上即可自动处理。

### 方式三：双击运行（仅 Windows）

双击 `extract_toc.exe` 文件，按照提示操作。

## 命令行参数

| 参数 | 说明 |
|------|------|
| `pdf_files` | PDF 文件路径（必需，可指定多个） |
| `-o, --output` | 输出文本文件路径（仅单文件时有效） |

## 输出示例

提取的目录结构如下所示：

```
第一部分 概述 (页码: 1)
 - 1.1 项目背景 (页码: 3)
 - 1.2 研究目标 (页码: 5)
   - 1.2.1 子目标一 (页码: 6)
   - 1.2.2 子目标二 (页码: 8)
第二部分 方法 (页码: 10)
```

## 文件说明

- `extract_toc.py` - 主脚本文件
- `extract_toc.exe` - Windows 可执行文件（无需 Python 环境）
- `*.pdf` - 示例 PDF 文件
- `*.txt` - 提取后的目录文本文件

## 注意事项

1. 确保 PDF 文件包含内置书签（目录）
2. 批量处理时，每个 PDF 文件会生成对应的 `.txt` 文件
3. 输出的文本文件默认保存在 PDF 文件同目录下
4. 如果 PDF 没有目录，程序会提示"该PDF文件没有目录（书签）"

## 系统要求

- Python 3.6+（使用脚本时）
- Windows 10/11（使用 exe 时，无需 Python）
