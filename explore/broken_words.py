import json
import re
from collections import Counter
from pathlib import Path

file_path = Path("data")
with open(file_path / "parsed" / "pages.jsonl", "r", encoding="utf-8") as f:
    counter = Counter()
    for line in f:
        page_data = json.loads(line)
        if page_data["doc_id"] != "thdc_brsr_2023_24":
            continue
        text = page_data["text"]
        if "�" in text:
            broken_words = re.findall(r"[A-Za-z�]*�[A-Za-z�]*", text)
            for word in broken_words:
                counter[word] += 1
    sorted_counter = sorted(counter.items(), key=lambda x: x[1], reverse=True)
    print(sorted_counter)
