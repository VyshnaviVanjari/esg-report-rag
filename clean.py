import json
from pathlib import Path

file_path = Path("data")
with (
    open(file_path / "parsed" / "pages.jsonl", "r", encoding="utf-8") as f,
    open(file_path / "parsed" / "pages_cleaned.jsonl", "w", encoding="utf-8") as out_f,
):
    for line in f:
        page_data = json.loads(line)
        if page_data["doc_id"] == "thdc_brsr_2023_24":
            page_data["text"] = page_data["text"].replace("�", "ti")
        else:
            page_data["text"] = page_data["text"].replace("�", "")
        json.dump(page_data, out_f)
        out_f.write("\n")
