import json

vocab = {
    0: b"a",
    1: b"b",
    2: b"ab",
    3: b"\xff"
}
original_vocab = vocab.copy()

new_vocab = {}
for id,token in vocab.items():
    vocab[id] = list(token)
with open("vocab.json", "w") as f:
    json.dump(vocab,f)

with open("vocab.json", "r") as f:
    vocab = json.load(f)
for id,token in vocab.items():
    new_vocab[int(id)] = bytes(token)

assert original_vocab == new_vocab, "fail to load the vocab"

