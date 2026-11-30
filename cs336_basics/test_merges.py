import json
merges = [
    (b"a", b"b"),
    (b"ab", b"c"),
    (b"abc", b"d")
]
new_merges = []
json_merges = []
restore_merges = []
for a,b in merges:
    new_merges.append((list(a),list(b)))

with open("merges.json", "w") as f:
    json.dump(new_merges,f)

with open("merges.json", "r") as f:
    json_merges = json.load(f)

for merge in json_merges:
   restore_merges.append((bytes(merge[0]),bytes(merge[1])))

print(merges)
print(restore_merges)