import re
from collections import Counter

log_file = "access.log"

ip_pattern = r"\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b"

ips = []

with open(log_file, "r") as file:
    for line in file:
        match = re.search(ip_pattern, line)
        if match:
            ips.append(match.group())

counter = Counter(ips)

print("IPs con mayor actividad:\n")

for ip, count in counter.most_common(10):
    print(f"{ip} - {count} conexiones")

print("\nPosibles IPs sospechosas (>50 conexiones):\n")

for ip, count in counter.items():
    if count > 50:
        print(f"ALERTA: {ip} tiene {count} conexiones")