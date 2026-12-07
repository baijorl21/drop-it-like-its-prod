"""Drop It Like It's Prod — one-line excuse, written to /output/entry.txt."""
import os

LINE = "Good news: query latency on prod is now zero — there is nothing left to query. I ran DROP DATABASE prod; because I thought the semicolon meant 'just kidding'. Restore running; my confidence is not."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
