#!/usr/bin/env python3

import socket
import time
import sys

SERVER_IP = "192.168.56.101"
SERVER_PORT = 5020

NUMBER_OF_CONNECTIONS = 300   
CONNECT_TIMEOUT = 2           


def main():
    held_sockets = []
    succeeded = 0
    failed = 0

    print(f"Opening up to {NUMBER_OF_CONNECTIONS} connections to "
          f"{SERVER_IP}:{SERVER_PORT} \n")

    for i in range(NUMBER_OF_CONNECTIONS):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(CONNECT_TIMEOUT)
            sock.connect((SERVER_IP, SERVER_PORT))
            held_sockets.append(sock)
            succeeded += 1
            if succeeded % 25 == 0:
                print(f"  {succeeded} connections open so far...")
        except Exception as e:
            failed += 1
            print(f"  Connection #{i+1} failed: {e}")
            break

    print(f"\nDone. Succeeded: {succeeded}, Failed: {failed}")
    print(f"{succeeded} sockets are now held open and idle.")

    try:
        while True:
            time.sleep(5)
    except KeyboardInterrupt:
        print("\nClosing all held connections...")
        for sock in held_sockets:
            try:
                sock.close()
            except Exception:
                pass
        print("Done.")


if __name__ == "__main__":
    main()
