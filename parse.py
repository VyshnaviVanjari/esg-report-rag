import csv
import json
from pathlib import Path

import pymupdf
import pymupdf4llm

file_path = Path("data")
with open(file_path / "manifest.csv", "r") as f:
    reader = csv.DictReader(f)

    with open(file_path / "parsed" / "pages.jsonl", "w", encoding="utf-8") as out_f:
        for row in reader:
            # print(row)
            doc = pymupdf.open(file_path / "raw" / row["filename"])
            # print(row['doc_id'], row['company'], row['fy_end'], len(doc))

            for i in range(len(doc)):
                # text = page.get_text()
                text = doc.to_markdown(pages=[i])
                char_count = len(text)
                page_number = i + 1
                page_data = {
                    "doc_id": row["doc_id"],
                    "company": row["company"],
                    "fiscal_year": row["fiscal_year"],
                    "fy_end": int(row["fy_end"]),
                    "doc_type": row["doc_type"],
                    "page_number": page_number,
                    "text": text,
                    "char_count": char_count,
                }
                out_f.write(json.dumps(page_data, ensure_ascii=False) + "\n")

# with open(file_path / "parsed" / "pages.jsonl", "r", encoding="utf-8") as f:
#     dict_of_docs = {}
#     for line in f:
#         page_data = json.loads(line)
#         total_chars = page_data["char_count"]
#         if page_data["doc_id"] not in dict_of_docs:
#             dict_of_docs[page_data["doc_id"]] = {
#                 "number_of_pages": 1,
#                 "total_chars": total_chars,
#                 "pages_less_than_50_chars": 1 if total_chars < 50 else 0,
#                 "page_numbers_of_short_pages": (
#                     [page_data["page_number"]] if total_chars < 50 else []
#                 ),
#             }
#         else:
#             dict_of_docs[page_data["doc_id"]]["number_of_pages"] += 1
#             dict_of_docs[page_data["doc_id"]]["total_chars"] += total_chars
#             if total_chars < 50:
#                 dict_of_docs[page_data["doc_id"]]["pages_less_than_50_chars"] += 1
#                 dict_of_docs[page_data["doc_id"]]["page_numbers_of_short_pages"].append(
#                     page_data["page_number"]
#                 )
#     print(dict_of_docs)


def print_doc_text_from_jsonl(doc_id: str, page_number: int = 0):
    with open(file_path / "parsed" / "pages.jsonl", "r", encoding="utf-8") as f:
        for line in f:
            page_data = json.loads(line)
            if page_data["doc_id"] == doc_id and page_data["page_number"] == page_number:
                print(page_data["text"])
                print("\n" + "-" * 40 + "\n")


# print_doc_text_from_jsonl("bpcl_sr_2023_24", 151)
