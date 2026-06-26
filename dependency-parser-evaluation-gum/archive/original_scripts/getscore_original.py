def compute_accuracy(gold_trees, predicted_trees):
    total_tokens = 0
    correct_head = 0
    correct_label = 0

    for gold_tree, predicted_tree in zip(gold_trees, predicted_trees):
        for gold_token, predicted_token in zip(gold_tree, predicted_tree):

            if len(gold_token) < 4 or len(predicted_token) < 4:
                continue

            if gold_token[2] == predicted_token[2]:
                correct_head += 1

            if gold_token[3] == predicted_token[3]:
                correct_label += 1

            total_tokens += 1

    uas = correct_head / total_tokens if total_tokens > 0 else 0
    las = correct_label / total_tokens if total_tokens > 0 else 0

    return uas, las

def read_conll_file(file_path):
    trees = []
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        tree = []
        for line in lines:
            line = line.strip()
            if line == "":
                if tree:
                    trees.append(tree)
                    tree = []
            else:
                tokens = line.split()
                tree.append(tokens)
        if tree:
            trees.append(tree)
    return trees

# 读取 gold 和 predicted 的句法分析结果
gold_trees = read_conll_file('/Users/shoumeiimouto/Desktop/syntactic parsing/project/UD_English-GUM/filtered_conllu_file_spacy.conllu 3')
predicted_trees = read_conll_file('/Users/shoumeiimouto/Desktop/syntactic parsing/project/UD_English-GUM/spacyoutput4.conllu')

# 计算 UAS 和 LAS
uas, las = compute_accuracy(gold_trees, predicted_trees)

# 打印结果
print("UAS:", uas)
print("LAS:", las)
