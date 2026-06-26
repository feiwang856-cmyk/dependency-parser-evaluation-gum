import spacy

nlp = spacy.load("en_core_web_sm")

def read_file(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()

def write_to_file(file_path, content):
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(content)

file_content = read_file("/Users/shoumeiimouto/Desktop/syntactic parsing/project/UD_English-GUM/gold_file_onlytagged_full.conllu")

doc = nlp(file_content)

conllu_str = ""
for token in doc:
    conllu_str += f"{token.i+1}\t{token.text}\t_\t{token.pos_}\t{token.tag_}\t_\t{token.head.i+1 if token.head != token else 0}\t{token.dep_}\t_\t_\n"
conllu_str += "\n"

write_to_file("spacyparseoutput.conllu", conllu_str)
