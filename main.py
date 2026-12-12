"""The Wi-Fi router's excuse for dropping the connection, in its own voice."""

import os

EXCUSE = "I blinked orange for three days. Nobody asked how I was doing."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(EXCUSE)
