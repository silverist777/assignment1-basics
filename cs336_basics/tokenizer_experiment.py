import regex as re
import random
from Tokenizer import Tokenizer
with open("/Users/emt/Workspace/cs336_code/assignment1-basics/data/TinyStoriesV2-GPT4-valid.txt", "r") as f:
    text = f.read()
    chunk = re.split(re.escape("<|endoftext|>"),text)

documents = random.sample(chunk,10)
len_bytes = 0
len_id = 0
ts_tokenizer = Tokenizer.from_files("vocab.json", "merges.json",special_tokens=["<|endoftext|>"])
for document in documents:
    len_bytes += len(document.encode("utf-8"))
    encode_id = ts_tokenizer.encode(document)
    len_id += len(encode_id)

comp_ratio = len_bytes / encode_id


