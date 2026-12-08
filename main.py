import os

os.makedirs('/output', exist_ok=True)
entry_text = "$55.80: overnight risk-off selling cracks the $57 floor, with liquidations printing the session low."
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(entry_text)
print("Entry written successfully.")
