from Tokenizer import Tokenizer
tokenizer = Tokenizer.from_files("vocab.json", "merges.json")

assert tokenizer.encode("ab") == [2]
assert tokenizer.decode([2]) == "ab"

print("Test passed!")