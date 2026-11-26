#!/usr/bin/env python3

import socket
from pymodbus.client import ModbusTcpClient

MODBUS_PORT = 5020
SUBNET_PREFIX = "192.168.56."   
HOST_RANGE = range(1, 255)
UNIT_ID_RANGE = range(0, 10)    
                                
def discover_hosts():
    print(f"--- Stage 1: scanning {SUBNET_PREFIX}0/24 for port {MODBUS_PORT} ---")
    found = []
    for last_octet in HOST_RANGE:
        ip = f"{SUBNET_PREFIX}{last_octet}"
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.2) 
        result = sock.connect_ex((ip, MODBUS_PORT))
        sock.close()
        if result == 0:
            print(f"  [+] {ip} has port {MODBUS_PORT} open")
            found.append(ip)
    if not found:
        print("  No hosts found with the Modbus port open.")
    return found


def enumerate_unit_ids(ip):
    print(f"\n--- Stage 2: enumerating unit IDs on {ip} ---")
    client = ModbusTcpClient(ip, port=MODBUS_PORT)
    if not client.connect():
        print(f"  Could not connect to {ip}")
        return

    for unit_id in UNIT_ID_RANGE:
        try:
            result = client.read_holding_registers(0, count=1, slave=unit_id)
            if result.isError():
                print(f"  Unit ID {unit_id}: exception/error response")
            else:
                print(f"  Unit ID {unit_id}: responded, register 0 = {result.registers[0]}")
        except Exception as e:
            print(f"  Unit ID {unit_id}: no response / timeout ({e})")

    client.close()


def main():
    hosts = discover_hosts()
    for ip in hosts:
        enumerate_unit_ids(ip)


if __name__ == "__main__":
    main()
