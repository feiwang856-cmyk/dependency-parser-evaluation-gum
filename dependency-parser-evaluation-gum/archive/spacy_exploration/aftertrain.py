import spacy

# 加载训练好的模型
output_dir = "/Users/shoumeiimouto/Desktop/syntactic parsing/project/UD_English-GUM/allspacy/finalmodel1/model-best"  # 替换为模型保存的实际路径
nlp = spacy.load(output_dir)

# 待解析的文本
text = "SpaCy is an amazing tool for natural language processing."

# 使用模型处理文本
doc = nlp(text)

# 打印词性标注、依存关系标签和头部索引
for token in doc:
    print(f"Token: {token.text}\t Head: {token.head.i}\t POS: {token.pos_}\t Dep: {token.dep_}")

#
# import spacy
#
# # 加载训练好的模型
# output_dir = "/Users/shoumeiimouto/Desktop/syntactic parsing/project/UD_English-GUM/allspacy/output5/model-best"  # 替换为模型保存的实际路径
# nlp = spacy.load(output_dir)
#
# # 读取文件内容
# input_file_path = "/Users/shoumeiimouto/Desktop/syntactic parsing/project/UD_English-GUM/en_gum-ud-test.txt"  # 替换为你的输入文件路径
# output_file_path = "newspacyresult.conllu"  # 输出文件路径
#
# with open(input_file_path, 'r', encoding='utf-8') as file:
#     text = file.read()
#
# # 使用模型处理文件内容
# doc = nlp(text)
#
# # 将结果写入文件
# with open(output_file_path, 'w', encoding='utf-8') as output_file:
#     for token in doc:
#         line = f"{token.text}\t{token.head.i}\t{token.pos_}\t{token.dep_}\n"
#         if line.startswith(" "):  # 跳过首字符为空格的行
#             continue
#         output_file.write(line)
#
# print(f"Results have been written to {output_file_path}")
