def extract_columns(input_file, output_file):
    with open(input_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    with open(output_file, 'w', encoding='utf-8') as f:
        for line in lines:
            if not line.startswith('_\tSPACE\t_SP\t_'):  # 如果不是需要删除的行，则进行处理
                if line.strip():  # 如果不是空行，则进行处理
                    columns = line.split('\t')
                    if len(columns) >= 6:  # 确保至少有6列
                        # 选择第 2、4、6 和 7 列，然后写入新文件
                        selected_columns = [columns[i] for i in [1, 3, 6, 7]]
                        f.write('\t'.join(selected_columns) + "\n")
                    else:
                        print("Skipping line with insufficient columns:", line)
            else:
                pass

# 使用示例
input_file = '/Users/shoumeiimouto/Desktop/syntactic parsing/project/UD_English-GUM/spacyoutput3.conllu'
output_file = ('spacyoutput4.conllu')
extract_columns(input_file, output_file)
