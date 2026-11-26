#!/usr/bin/env python3

from scapy.all import sniff, TCP, Raw

MODBUS_PORT = 5020

# Modbus function codes it would be possible to see and read
FUNCTION_CODES = {
    1: "Read Coils",
    2: "Read Discrete Inputs",
    3: "Read Holding Registers",
    4: "Read Input Registers",
    5: "Write Single Coil",
    6: "Write Single Register",
    15: "Write Multiple Coils",
    16: "Write Multiple Registers",
}


def parse_modbus_tcp(payload: bytes):

    if len(payload) < 8:
        return None  
    transaction_id = int.from_bytes(payload[0:2], "big")
    protocol_id = int.from_bytes(payload[2:4], "big")
    length = int.from_bytes(payload[4:6], "big")
    unit_id = payload[6]
    function_code = payload[7]
    data = payload[8:]

    if protocol_id != 0:
        return None 

    return {
        "transaction_id": transaction_id,
        "unit_id": unit_id,
        "function_code": function_code,
        "function_name": FUNCTION_CODES.get(function_code, f"Unknown ({function_code})"),
        "data": data.hex(),
    }


def handle_packet(packet):
    if packet.haslayer(TCP) and packet.haslayer(Raw):
        payload = bytes(packet[Raw].load)
        parsed = parse_modbus_tcp(payload)
        if parsed:
            src = packet[0][1].src if packet.haslayer("IP") else "?"
            dst = packet[0][1].dst if packet.haslayer("IP") else "?"
            print(
                f"[{src} -> {dst}] "
                f"TxID={parsed['transaction_id']} "
                f"Unit={parsed['unit_id']} "
                f"FuncCode={parsed['function_code']} ({parsed['function_name']}) "
                f"Data={parsed['data']}"
            )


def main():
    print(f"Passively sniffing Modbus TCP traffic on port {MODBUS_PORT}...")
    print("Press Ctrl+C to stop.\n")
    # filter, only capture tcp packets on the Modbus port
    sniff(filter=f"tcp port {MODBUS_PORT}", prn=handle_packet, store=False)


if __name__ == "__main__":
    main()
