def compare_first_column(file1, file2):
    with open(file1, 'r') as f1, open(file2, 'r') as f2:
        lines1 = f1.readlines()
        lines2 = f2.readlines()
    
    j = 0

    for i, (line1, line2) in enumerate(zip(lines1, lines2), 1):
        columns1 = line1.strip().split('\t')
        columns2 = line2.strip().split('\t')
        if columns1[0] != columns2[0]:
            j += 1
            print(f"第 {i} 行的第一列不相同：{columns1[0]} != {columns2[0]}")
    print("多少行不一样：", j)
file1_path = "/Users/xiaotianluo/PycharmProjects/schoolwork/syntactic parsing/final project/uuparser/spacyoutput4.conllu"
file2_path = "/Users/xiaotianluo/PycharmProjects/schoolwork/syntactic parsing/final project/stanford-corenlp-4.5.6/filtered_conllu_file.conllu 3"
compare_first_column(file1_path, file2_path)


