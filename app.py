from flask import Flask, request, jsonify
from flask_cors import CORS

from tokenizer import (
    character_tokenizer,
    fixed_character_tokenizer,
    word_tokenizer,
    subword_tokenizer,
    token_positions
)

app = Flask(__name__)

CORS(app)


@app.route("/")
def home():
    return "Tokenizer Backend is Running!"


@app.route("/tokenize", methods=["POST"])
def tokenize():

    data = request.get_json()

    text = data.get("text", "")

    method = data.get("method", "character")

    size = int(data.get("size", 3))


    if method == "character":

        tokens = character_tokenizer(text)

    elif method == "fixed":

        tokens = fixed_character_tokenizer(text, size)

    elif method == "word":

        tokens = word_tokenizer(text)

    elif method == "subword":

        tokens = subword_tokenizer(text)

    else:

        return jsonify({
            "error": "Invalid Tokenization Method"
        }), 400


    return jsonify({

        "tokens": tokens,

        "count": len(tokens),

        "positions": token_positions(tokens)

    })


if __name__ == "__main__":
    app.run(debug=True)