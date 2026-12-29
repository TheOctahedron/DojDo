dict_dojdo = {} # TEMPORARY PLACEHOLDER

def tokenizer(input):
    input = ["hi", "world"]
    output = []

    for inputted_word in input:

        for dict_index, dict_word in dict_dojdo.items():
            if dict_word == inputted_word:
                output.append(dict_index)

        if inputted_word not in dict_dojdo.values():
            output.append("NOT_FOUND:(")