bpcl_sr_2023_24, 1, Got text present in image along with normal text. However that text is just a title it seems not important, for few more pages, mostly looks fine, only for few images text is editable, other cases it is just an image
thdc_brsr_2023_24, 2, ti is wrongly coiming everywhere in the doc (reporƟng, DescripƟon, GeneraƟon, enƟty), when copied it is coming as null character (genera on)
thdc_brsr_2023_24, 29, row label, the values come one by one in the next lines, not side by side and then followed by the next row label
bpcl_sr_2023_24, 53, table continued to this page and column labels exist
bpcl_sr_2023_24, 67, two column page and text extraction is proper, however table text came first, and then the two columns text
crisil_ar_2025, 130, pie chart text is extracted
OCR not used; text inside images (titles, some infographics) is not extracted.
The "ti" problem changed form. It's now � (the Unicode "replacement character"), and it's worse than before. Look at "Par�culate ma�er": the first � is "ti" (Particulate), the second is "tt" (matter). The plain extractor gave distinct wrong characters; pymupdf4llm collapses different ligatures into the same �, so the information about which one it was is gone. A simple find-and-replace can't fully fix it.
The rupee sign became a backtick: `0.13Kwh/`` should be ₹. Another font-mapping fault.
Merged cells broke: in the "Remarks" column ("Offi d", "fice an") and the air-emissions table, where one long merged cell got split across rows. Your Straive specialism, showing up exactly as you described. Leave it for this project.
Footer noise: "201" (printed page number) and the slogan "GENERATING POWER… TRANSMITTING PROSPERITY…" repeat on every page.
tt/ft ligatures and letter-spacing not fixed