import json
from tokenize_fast import train_bpe
def save_tokenizer(vocab, merges, vocabfilepath, mergesfilepath):
    # serialization:bytes to list
    ser_vocab = {}
    ser_merges = []
    for id, token in vocab.items():
        ser_vocab[id] = list(token)
    for merge in merges:
        ser_merges.append((list(merge[0]), list(merge[1])))

    with open(vocabfilepath, "w") as f:
        json.dump(ser_vocab, f)

    with open(mergesfilepath, "w") as f:
        json.dump(ser_merges, f)

vocab,merges = train_bpe("data/TinyStoriesV2-GPT4-train.txt",10000,["<|endoftext|>"])

save_tokenizer(vocab, merges, "tinystories_vocab_10k.json", "tinystories_merges_10k.json")
