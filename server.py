#!/usr/bin/env python3

from pymodbus.datastore import (
    ModbusSequentialDataBlock,
    ModbusDeviceContext,
    ModbusServerContext,
)
from pymodbus.server import StartTcpServer
import logging

logging.basicConfig()
log = logging.getLogger("pymodbus")
log.setLevel(logging.DEBUG)

def build_datastore():

    coils = ModbusSequentialDataBlock(1, [0] * 10)
    discrete_inputs = ModbusSequentialDataBlock(1, [0] * 10)
    holding_registers = ModbusSequentialDataBlock(1, [50] * 10)
    input_registers = ModbusSequentialDataBlock(1, [0] * 10)
    store = ModbusDeviceContext(
        di=discrete_inputs,
        co=coils,
        hr=holding_registers,
        ir=input_registers,
    )

    context = ModbusServerContext(devices=store, single=True)
    return context


def main():
    context = build_datastore()

    address = ("192.168.56.101", 5020)

    print(f"Starting Modbus TCP server on {address[0]}:{address[1]} ...")

    StartTcpServer(context=context, address=address)


if __name__ == "__main__":
    main()
