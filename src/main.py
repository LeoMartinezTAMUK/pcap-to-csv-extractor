import pyshark
import csv

# Load PCAP file
cap = pyshark.FileCapture('example.pcap')

# Open a CSV file for writing
with open('output.csv', 'w', newline='') as csvfile:
    csvwriter = csv.writer(csvfile)
    # Write header
    csvwriter.writerow([
        'No.', 'Timestamp', 'Source', 'Destination', 'Protocol', 'Length', 'Info',
        'Source Port', 'Destination Port', 'TCP Flags', 'TTL', 'Sequence Number', 'Acknowledgment Number'
    ])

    for packet in cap:
        try:
            # Extract general features
            src = packet.ip.src if hasattr(packet, 'ip') and hasattr(packet.ip, 'src') else 'N/A'
            dst = packet.ip.dst if hasattr(packet, 'ip') and hasattr(packet.ip, 'dst') else 'N/A'
            protocol = packet.highest_layer if hasattr(packet, 'highest_layer') else 'N/A'
            length = packet.length if hasattr(packet, 'length') else 'N/A'
            info = getattr(packet, 'info', 'N/A')  # Safely access `info` if it exists
            
            # Extract TCP/UDP-specific features
            src_port = packet[packet.transport_layer].srcport if hasattr(packet, 'transport_layer') else 'N/A'
            dst_port = packet[packet.transport_layer].dstport if hasattr(packet, 'transport_layer') else 'N/A'
            tcp_flags = packet.tcp.flags if hasattr(packet, 'tcp') and hasattr(packet.tcp, 'flags') else 'N/A'
            ttl = packet.ip.ttl if hasattr(packet, 'ip') and hasattr(packet.ip, 'ttl') else 'N/A'

            # Extract additional TCP features
            seq_number = packet.tcp.seq if hasattr(packet, 'tcp') and hasattr(packet.tcp, 'seq') else 'N/A'
            ack_number = packet.tcp.ack if hasattr(packet, 'tcp') and hasattr(packet.tcp, 'ack') else 'N/A'

            # Write row
            csvwriter.writerow([
                packet.number,
                packet.sniff_time,
                src,
                dst,
                protocol,
                length,
                info,
                src_port,
                dst_port,
                tcp_flags,
                ttl,
                seq_number,
                ack_number
            ])
        except Exception as e:
            print(f"Error processing packet: {e}")
            continue

print("PCAP conversion to CSV completed!")
