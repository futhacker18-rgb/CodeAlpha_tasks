from scapy.all import ICMP, IP, Raw, TCP, UDP, conf, sniff

def analyze_packet(packet):
    if packet.haslayer(IP):
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        
        if packet.haslayer(TCP):
            protocol = "TCP"
            ports = f"{packet[TCP].sport} -> {packet[TCP].dport}"
        elif packet.haslayer(UDP):
            protocol = "UDP"
            ports = f"{packet[UDP].sport} -> {packet[UDP].dport}"
        elif packet.haslayer(ICMP):
            protocol = "ICMP"
            ports = "N/A"
        else:
            protocol = str(packet[IP].proto)
            ports = "N/A"

        print(f"[+] {protocol:4s} | {src_ip} --> {dst_ip} | Ports: {ports}")

        if packet.haslayer(Raw):
            payload = packet[Raw].load[:40]
            print(f"    Payload: {payload}\n")
print("Sniffing 20 packets.... Refresh a website to see traffic!\n")
sniff(count=20, prn=analyze_packet, L2socket=conf.L3socket)
print("\nDone! Captured 20 packets.")
