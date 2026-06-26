import spacy
from spacy.tokens import DocBin
from spacy.training.example import Example

# 加载空白的 Spacy 模型
nlp = spacy.blank("en")

# 添加需要的组件
nlp.add_pipe("parser")

# 加载训练数据
train_doc_bin = DocBin().from_disk("/Users/shoumeiimouto/Desktop/syntactic parsing/project/UD_English-GUM/allspacy/en_gum-ud-train.spacy")
train_docs = list(train_doc_bin.get_docs(nlp.vocab))

# 定义训练循环
optimizer = nlp.begin_training()
for epoch in range(10):  # 迭代次数
    losses = {}
    for doc in train_docs:
        example = Example.from_dict(doc, {"heads": [token.head.i for token in doc], "deps": [token.dep_ for token in doc]})
        nlp.update([example], sgd=optimizer, losses=losses)
    print(f"Epoch {epoch}, Losses: {losses}")

# 保存模型
nlp.to_disk("/Users/shoumeiimouto/Desktop/syntactic parsing/project/UD_English-GUM/allspacy/model")
