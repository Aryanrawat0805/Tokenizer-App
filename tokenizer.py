from tokenizers import Tokenizer

# Load trained BPE tokenizer
bpe_tokenizer = Tokenizer.from_file("tokenizer.json")


# Character Level Tokenizer
def character_tokenizer(text):
    return list(text)


# Fixed Character Length Tokenizer
def fixed_character_tokenizer(text, size):
    tokens = []

    for i in range(0, len(text), size):
        tokens.append(text[i:i + size])

    return tokens


# Word Level Tokenizer
def word_tokenizer(text):
    return text.split()


# Subword Level Tokenizer (BPE)
def subword_tokenizer(text):

    encoding = bpe_tokenizer.encode(text)

    return encoding.tokens


# Token Positions
def token_positions(tokens):

    positions = []

    for index, token in enumerate(tokens):

        positions.append({
            "token": token,
            "index": index
        })

    return positions