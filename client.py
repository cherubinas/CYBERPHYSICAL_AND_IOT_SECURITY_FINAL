#!/usr/bin/env python3

from pymodbus.client import ModbusTcpClient

SERVER_IP = "192.168.56.101"
SERVER_PORT = 5020


def main():
    client = ModbusTcpClient(SERVER_IP, port=SERVER_PORT)

    connected = client.connect()
    if not connected:
        print(f"Could not connect to {SERVER_IP}:{SERVER_PORT}")
        return

    print(f"Connected to Modbus server at {SERVER_IP}:{SERVER_PORT}\n")

    print("--- Reading current state ---")
    coil_result = client.read_coils(0, count=1)
    reg_result = client.read_holding_registers(0, count=1)

    if coil_result.isError() or reg_result.isError():
        print("Error reading from the device:", coil_result, reg_result)
    else:
        print(f"Valve state (coil 0):        {coil_result.bits[0]}")
        print(f"Tank level (register 0):     {reg_result.registers[0]}")

    # Write new values 
    print("\n--- Writing new values (opening valve, setting tank to 75) ---")
    client.write_coil(0, True)          # open the valve
    client.write_register(0, 75)        # set tank level to 75

    print("\n--- Reading state again to confirm the write ---")
    coil_result = client.read_coils(0, count=1)
    reg_result = client.read_holding_registers(0, count=1)

    if coil_result.isError() or reg_result.isError():
        print("Error reading from the device:", coil_result, reg_result)
    else:
        print(f"Valve state (coil 0):        {coil_result.bits[0]}")
        print(f"Tank level (register 0):     {reg_result.registers[0]}")

    client.close()
    print("\nDone.")


if __name__ == "__main__":
    main()
