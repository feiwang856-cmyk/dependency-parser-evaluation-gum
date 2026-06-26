import spacy

# 加载训练好的模型
model_path = "/Users/shoumeiimouto/Desktop/syntactic parsing/project/UD_English-GUM/allspacy/output4"
nlp = spacy.load(model_path)

# 读取文件中的文本内容
def read_text_from_file(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()

# 待处理的文件路径
file_path = "/Users/shoumeiimouto/Desktop/syntactic parsing/project/UD_English-GUM/en_gum-ud-test.txt"

# 从文件中读取文本
text = read_text_from_file(file_path)

# 处理文本
doc = nlp(text)

# 打印词性标注、依存关系标签和头部索引
# for token in doc:
    # print(f"Token: {token.text}\t  POS: {token.pos}\t Head: {token.head.i} Dep: {token.dep}\t ")

print(doc)