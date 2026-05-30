import os

# 1. 读取词表
def load_word_list(file_path):
    words = []
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#'):
                    words.append(line)
    except FileNotFoundError:
        print(f"错误：找不到词表文件 '{file_path}'")
        print(f"当前工作目录：{os.getcwd()}")
        print("请确保 ci_biao.txt 在当前目录下")
        return None
    return words

# 2. 分词函数（最长匹配）
def segment_text(text, word_list):
    # 按长度从长到短排序
    word_list_sorted = sorted(word_list, key=len, reverse=True)
    result = []
    i = 0
    while i < len(text):
        matched = False
        for word in word_list_sorted:
            if text[i:i+len(word)] == word:
                result.append(word)
                i += len(word)
                matched = True
                break
        if not matched:
            # 没匹配到就跳过当前字符
            i += 1
    return result

# 3. 统计一个文本中出现在词表的词语数量
def count_matches(content, word_list, word_set):
    tokens = segment_text(content, word_list)
    return sum(1 for token in tokens if token in word_set)

# 4. 主程序
def main():
    # 获取当前脚本所在目录
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # 词表文件路径
    word_file = os.path.join(current_dir, "ci_biao.txt")
    
    # 加载词表
    word_list = load_word_list(word_file)
    if word_list is None:
        return
    
    word_set = set(word_list)
    print(f"成功加载词表，共 {len(word_list)} 个词\n")
    
    # 获取所有 doc 开头的 txt 文件
    all_files = os.listdir(current_dir)
    text_files = [f for f in all_files if f.startswith('doc') and f.endswith('.txt')]
    text_files.sort()  # 排序
    
    if not text_files:
        print("错误：没有找到任何 doc*.txt 文件")
        print(f"当前目录：{current_dir}")
        print("目录中的文件：", all_files)
        return
    
    # 处理每个文件
    print("分词统计结果：")
    print("-" * 50)
    for filename in text_files:
        filepath = os.path.join(current_dir, filename)
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            count = count_matches(content, word_list, word_set)
            print(f"{filename}: {count} 个词")
        except Exception as e:
            print(f"{filename}: 读取失败 - {e}")
    
    # 保存结果到文件
    with open(os.path.join(current_dir, "result.txt"), 'w', encoding='utf-8') as out:
        for filename in text_files:
            filepath = os.path.join(current_dir, filename)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            count = count_matches(content, word_list, word_set)
            out.write(f"{filename}: {count}\n")
    print("\n结果已保存到 result.txt")

if __name__ == "__main__":
    main()
    input("按回车键退出...")