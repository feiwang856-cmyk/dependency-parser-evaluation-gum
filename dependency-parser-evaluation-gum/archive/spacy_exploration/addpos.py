# def process_files(source_file, target_file, output_file):
#     with open(source_file, 'r') as src, open(target_file, 'r') as tgt:
#         # 读取源文件和目标文件的内容
#         src_lines = src.readlines()
#         tgt_lines = tgt.readlines()
#
#     # 确保源文件和目标文件行数相同
#     if len(src_lines) != len(tgt_lines):
#         raise ValueError("Source and target files have different number of lines.")
#
#     with open(output_file, 'w') as out:
#         for src_line, tgt_line in zip(src_lines, tgt_lines):
#             # 处理源文件的每一行，提取第二列
#             src_cols = src_line.strip().split('\t')
#             src_second_col = src_cols[1] if len(src_cols) > 1 else ''
#
#             # 处理目标文件的每一行，添加源文件的第二列到目标文件的第二列后
#             tgt_cols = tgt_line.strip().split('\t')
#             if len(tgt_cols) > 1:
#                 # 将源文件的第二列追加到目标文件的第二列之后
#                 tgt_cols[1] += f'\t{src_second_col}'
#                 new_line = '\t'.join(tgt_cols)
#             else:
#                 # 如果目标文件第二列不存在，则添加源文件的第二列
#                 new_line = tgt_line.strip() + f'\t{src_second_col}'
#
#             # 写入到输出文件
#             out.write(new_line + '\n')
#
#
# # 文件路径
# source_file = '/Users/shoumeiimouto/Desktop/syntactic parsing/project/UD_English-GUM/allspacy/fourspacy.conllu'  # 包含要提取的第二列的文件
# target_file = '/Users/shoumeiimouto/Desktop/syntactic parsing/project/UD_English-GUM/allspacy/newspacyresult1.conllu'  # 要更新的文件
# output_file = 'newspacyresult2.conllu'  # 输出结果的文件
#
# # 执行处理
# process_files(source_file, target_file, output_file)

def swap_columns(input_file, output_file):
    with open(input_file, 'r') as infile:
        lines = infile.readlines()

    with open(output_file, 'w') as outfile:
        for line in lines:
            # 拆分行中的列
            cols = line.strip().split('\t')
            # 确保列数足够
            if len(cols) >= 3:
                # 交换第二列和第三列
                cols[1], cols[2] = cols[2], cols[1]
            # 重新组合列并写入输出文件
            new_line = '\t'.join(cols)
            outfile.write(new_line + '\n')

# 文件路径
input_file = '/Users/shoumeiimouto/Desktop/syntactic parsing/project/UD_English-GUM/allspacy/newspacyresult2.conllu'   # 需要处理的输入文件
output_file = 'newspacyresult3.conllu' # 处理后的输出文件

# 执行处理
swap_columns(input_file, output_file)
