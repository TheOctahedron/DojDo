import json
from pathlib import Path

VOCAB_PATH = Path("data", "vocab.json").open(encoding="utf-8")

token_dict = json.load(VOCAB_PATH)

def tokenizer(message) -> list:
    tokenized = []

    for text in message:

        for token, token_id in token_dict.items():
            if token == text:
                tokenized.append(token_id)

        if text not in token_dict.keys():
            tokenized.append("NOT_FOUND:(")

    return tokenized