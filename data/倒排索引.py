import os
from collections import defaultdict

def load_word_list(file_path):
    """读取词表"""
    words = []
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#'):
                    words.append(line)
    except FileNotFoundError:
        print(f"找不到文件: {file_path}")
        return None
    return words

def segment_text(text, word_list):
    """最长匹配分词"""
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
            i += 1
    return result

def build_inverted_index(folder_path, word_list):
    """构建倒排索引"""
    inverted_index = defaultdict(set)
    
    all_files = os.listdir(folder_path)
    doc_files = [f for f in all_files if f.endswith('.txt') and f != 'ci_biao.txt']
    doc_files.sort()
    
    print(f"正在处理 {len(doc_files)} 个文档...")
    
    for filename in doc_files:
        filepath = os.path.join(folder_path, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        words = segment_text(content, word_list)
        unique_words = set(words)
        
        for word in unique_words:
            inverted_index[word].add(filename)
        
        print(f"  已完成: {filename}")
    
    return {word: list(docs) for word, docs in inverted_index.items()}

def main():
    folder = os.path.dirname(os.path.abspath(__file__))
    
    word_file = os.path.join(folder, "ci_biao.txt")
    word_list = load_word_list(word_file)
    if word_list is None:
        return
    
    print(f"加载了 {len(word_list)} 个词\n")
    
    print("开始构建倒排索引...")
    inverted_index = build_inverted_index(folder, word_list)
    
    print(f"\n倒排索引构建完成！")
    print(f"共索引了 {len(inverted_index)} 个不同的词\n")
    
    # 交互式查询（不保存文件）
    print("=" * 50)
    print("进入查询模式（输入 q 退出）")
    print("=" * 50)
    
    while True:
        word = input("\n请输入要查询的词: ").strip()
        
        if word.lower() == 'q':
            print("退出程序")
            break
        
        if not word:
            continue
        
        docs = inverted_index.get(word, [])
        
        if docs:
            print(f"\n【{word}】出现在 {len(docs)} 个文档中:")
            for i, doc in enumerate(docs, 1):
                print(f"  {i}. {doc}")
        else:
            print(f"\n【{word}】没有出现在任何文档中")
        
        print("-" * 40)

if __name__ == "__main__":
    main()