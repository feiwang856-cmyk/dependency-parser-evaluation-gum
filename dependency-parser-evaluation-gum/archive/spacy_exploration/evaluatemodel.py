# import spacy
# import os
#
# # 模型路径
# model_path = "/Users/shoumeiimouto/Desktop/syntactic parsing/project/UD_English-GUM/allspacy/output/model-best"
#
# # 加载保存的模型
# nlp = spacy.load(model_path)
#
# # 输入文件路径
# input_file_path = "/Users/shoumeiimouto/Desktop/syntactic parsing/project/UD_English-GUM/en_gum-ud-test.txt"  # 替换为你的输入文件路径
#
# # 输出文件路径
# output_file_path = "/Users/shoumeiimouto/Desktop/syntactic parsing/project/UD_English-GUM/new_new_gum.conllu"  # 替换为你的输出文件路径
#
# # 读取输入文件内容
# with open(input_file_path, "r", encoding="utf-8") as input_file:
#     article = input_file.read()
#
# # 使用模型处理文章
# doc = nlp(article)
#
# # 打开输出文件
# with open(output_file_path, "w", encoding="utf-8") as output_file:
#     # 输出分析结果
#     for token in doc:
#         output_file.write(f"Token: {token.text}, POS: {token.pos_}, Dep: {token.dep_}, Head: {token.head.text}\n")
#
# print(f"Parsing results have been written to {output_file_path}")


# import spacy
# from spacy_conll import ConllFormatter
#
# # 加载保存的模型
# model_path = "output/model-best"
# nlp = spacy.load(model_path)
#
# # 注册 conll_formatter 到管道中
# conll_formatter = ConllFormatter(nlp)
# nlp.add_pipe("conll_formatter", after="parser")
#
# # 输入文件路径
# input_file_path = "/Users/shoumeiimouto/Desktop/syntactic parsing/project/UD_English-GUM/en_gum-ud-test.txt"  # 替换为你的输入文件路径
#
# # 输出文件路径
# output_file_path = "/Users/shoumeiimouto/Desktop/syntactic parsing/project/UD_English-GUM/new_gum.conllu"  # 替换为你的输出文件路径
#
# # 读取输入文件内容
# with open(input_file_path, "r", encoding="utf-8") as input_file:
#     article = input_file.read()
#
# # 使用模型处理文章
# doc = nlp(article)
#
# # 获取 CoNLL-U 格式输出
# conll_str = doc._.conll_str
#
# # 将 CoNLL-U 格式结果写入文件
# with open(output_file_path, "w", encoding="utf-8") as f:
#     f.write(conll_str)
#
# print(f"CoNLL-U formatted output written to {output_file_path}")
#


import spacy

# 加载保存的模型
model_path = "output/model-best"
nlp = spacy.load(model_path)

# 确认 'tagger' 在模型管道中
if "tagger" not in nlp.pipe_names:
    # 如果没有，则添加 'tagger' 组件并初始化
    nlp.add_pipe("tagger", before="parser")
    nlp.initialize()

# 从文件中读取文章
input_file_path = "/Users/shoumeiimouto/Desktop/syntactic parsing/project/UD_English-GUM/en_gum-ud-test.txt"
with open(input_file_path, "r") as file:
    article = file.read()

# 使用模型处理文章
doc = nlp(article)

# 将结果写入输出文件
output_file_path = "/Users/shoumeiimouto/Desktop/syntactic parsing/project/UD_English-GUM/new_gum.conllu"
with open(output_file_path, "w") as file:
    for token in doc:
        file.write(f"Token: {token.text}, POS: {token.pos_}, Dep: {token.dep_}, Head: {token.head.text}\n")

print("Analysis completed and written to output.txt")
