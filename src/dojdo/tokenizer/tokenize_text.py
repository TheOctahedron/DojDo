dict_dojdo = {} # TEMPORARY PLACEHOLDER

def tokenizer(message) -> list:
    tokenized = []

    for word in message:

        for index_token, token in dict_dojdo.items():
            if token == word:
                tokenized.append(index_token)

        if word not in dict_dojdo.values():
            tokenized.append("NOT_FOUND:(")

    return tokenized