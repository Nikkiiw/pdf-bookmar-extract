import sys
import os
import argparse

# 现在尝试导入 PyMuPDF
try:
    import fitz
except ImportError as e:
    print(f"✗ 导入失败: {e}")
    print("\n请尝试以下步骤：")
    print("1. 运行: python -m pip install --upgrade PyMuPDF")
    print("2. 如果还不行，运行: pip install --force-reinstall PyMuPDF")
    sys.exit(1)

# 设置标准输出编码为 UTF-8，防止 Windows 下打印非 GBK 字符报错
import io
if hasattr(sys.stdout, 'buffer'):
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def extract_toc_hierarchy(pdf_path, output_file=None, indent_char=" - "):
    """
    提取PDF的完整目录层级
    
    Args:
        pdf_path: PDF文件路径
        output_file: 输出文件路径 (可选)
        indent_char: 层级分隔符
    """
    try:
        if not os.path.exists(pdf_path):
            print(f"错误: 找不到文件 '{pdf_path}'")
            return

        # 打开PDF文件
        doc = fitz.open(pdf_path)
        
        # 获取目录 (Table of Contents)
        toc = doc.get_toc()
        
        if not toc:
            print(f"该PDF文件 '{os.path.basename(pdf_path)}' 没有目录（书签）")
            return
        
        # 存储目录结构
        toc_lines = []
        
        for item in toc:
            level, title, page = item  # level: 层级(1开始), title: 标题, page: 页码
            
            # 标准化标题文本（移除多余空白字符）
            title = title.strip()
            
            # 根据层级调整
            toc_lines.append({
                'level': level,
                'title': title,
                'page': page,
                'path': []  # 存储完整路径
            })
        
        # 构建层级路径
        current_path = []
        output_buffer = []
        
        for i, item in enumerate(toc_lines):
            level = item['level']
            
            # 调整当前路径到正确层级
            if level <= len(current_path):
                current_path = current_path[:level-1]
            current_path.append(item['title'])
            
            # 存储完整路径
            item['path'] = current_path.copy()
            
            # 生成输出字符串
            output_str = f"{indent_char.join(current_path)} (页码: {item['page']})"
            output_buffer.append(output_str)
            print(output_str)
        
        doc.close()

        # 如果指定了输出文件，则写入
        if output_file:
            try:
                with open(output_file, 'w', encoding='utf-8') as f:
                    f.write('\n'.join(output_buffer))
                print(f"\n✓ 结果已成功保存到: {output_file}")
            except Exception as write_err:
                print(f"✗ 写入文件时出错: {write_err}")
        
    except Exception as e:
        print(f"处理PDF时出错: {e}")
        sys.exit(1)

# 使用示例
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="提取 PDF 目录并保存为文本文件")
    parser.add_argument("pdf_files", nargs="+", help="PDF 文件的路径（可拖拽多个文件）")
    parser.add_argument("-o", "--output", help="输出文本文件的路径 (仅单文件时有效)")

    try:
        args = parser.parse_args()
    except SystemExit:
        # 没有参数时（双击运行），显示帮助并暂停
        input("\n按 Enter 键退出...")
        sys.exit(0)

    success_count = 0
    total = len(args.pdf_files)

    for i, pdf_path in enumerate(args.pdf_files):
        if total > 1:
            print(f"\n{'='*60}")
            print(f"处理文件 [{i+1}/{total}]: {os.path.basename(pdf_path)}")
            print(f"{'='*60}")

        # 多文件时忽略 -o，始终使用默认输出名
        if args.output and total == 1:
            output_file = args.output
        else:
            output_file = os.path.splitext(pdf_path)[0] + ".txt"

        extract_toc_hierarchy(pdf_path, output_file)
        success_count += 1

    if total > 1:
        print(f"\n全部完成: {success_count}/{total} 个文件处理成功")

    # 拖拽运行时保持窗口打开
    input("\n按 Enter 键退出...")