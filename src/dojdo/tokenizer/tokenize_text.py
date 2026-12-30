dict_dojdo = {} # TEMPORARY PLACEHOLDER

def tokenizer(message) -> list:
    tokenized = []

    for text in message:

        for token, token_id in dict_dojdo.items():
            if token == text:
                tokenized.append(token_id)

        if text not in dict_dojdo.values():
            tokenized.append("NOT_FOUND:(")

    return tokenized