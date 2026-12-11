import json
from collections import Counter
from pathlib import Path

file_path = Path("data")
# with open(file_path / "parsed" / "pages.jsonl", "r", encoding="utf-8") as f:
#     counter = Counter()
#     for line in f:
#         page_data = json.loads(line)
#         text = page_data["text"]
#         if "`" in text:
#            counter[page_data["doc_id"]] += 1
#         for char in text:
#             if ord(char) > 127:
#                 counter[page_data["doc_id"] + " " + char] += 1
# # top 20 in the counter
# print(counter.most_common(20))
# print(counter)
# for doc_id, count in counter.most_common(20):
#     doc_id, char = doc_id.split(" ")
#     print(f"{doc_id}: {char} {count}")

with open(file_path / "parsed" / "pages.jsonl", "r", encoding="utf-8") as f:
    counter = Counter()
    for line in f:
        page_data = json.loads(line)
        if page_data["doc_id"] in counter and counter[page_data["doc_id"]] >= 5:
            continue
        text = page_data["text"]
        if "�" in text:
            counter[page_data["doc_id"]] += 1
            ind = -1
            for i, char in enumerate(text):
                if char == "�":
                    ind = i
            if ind:
                print(
                    f"{page_data['doc_id']} {ind} {text[ind-20:ind+20]} {page_data['page_number']}"
                )
                print("--" * 20)
