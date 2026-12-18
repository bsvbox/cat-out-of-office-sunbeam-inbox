import os

LINE = (
    "My human is on vacation, so this inbox is now a sunbeam with Wi-Fi: "
    "I'll nap on the warm keyboard and answer nothing until the neighbor refills my bowl at six."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
