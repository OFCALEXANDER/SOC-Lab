from scapy.all import rdpcap

packets = rdpcap("traffic.pcap")

ip_counter = {}

for packet in packets:
    if packet.haslayer("IP"):
        src = packet["IP"].src

        if src in ip_counter:
            ip_counter[src] += 1
        else:
            ip_counter[src] = 1

print("Top IPs en el tráfico:\n")

sorted_ips = sorted(ip_counter.items(), key=lambda x: x[1], reverse=True)

for ip, count in sorted_ips[:10]:
    print(f"{ip} -> {count} paquetes")