import socket
from threading import Thread

def mod_exp(base, exp, mod):
    return pow(base, exp, mod)

# Fixed private key for MITM
pr = 7

def handle_client(conn, addr, name, partner_conn, pr, PR):
    while True:
        data = conn.recv(1024).decode()
        if not data:
            break
        print(f"{name} sent: {data}")

        # Intercept and replace public key with MITM’s own
        if "PUBLIC_KEY" in data:
            print(f"Intercepted {name}'s public key.")
            fake_msg = f"PUBLIC_KEY:{PR}"
            partner_conn.send(fake_msg.encode())
        else:
            partner_conn.send(data.encode())

    conn.close()

def main():
    print("=== MITM Server Running ===")
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(('localhost', 5000))
    server.listen(2)

    print("Waiting for User1 and User2 to connect...")
    conn1, addr1 = server.accept()
    print(f"User1 connected from {addr1}")
    conn2, addr2 = server.accept()
    print(f"User2 connected from {addr2}")

    # Wait until p,g message is properly received
    data = conn1.recv(1024).decode().strip()
    if "," not in data:
        print("Invalid parameter message received. Waiting for proper input...")
        data = conn1.recv(1024).decode().strip()

    p, g = map(int, data.split(","))
    print(f"Received parameters -> p={p}, g={g}")
    conn2.send(data.encode())

    # Compute MITM’s public key
    PR = mod_exp(g, pr, p)
    print(f"MITM’s public key: {PR}")

    # Start two threads for interception
    Thread(target=handle_client, args=(conn1, addr1, "User1", conn2, pr, PR)).start()
    Thread(target=handle_client, args=(conn2, addr2, "User2", conn1, pr, PR)).start()

if __name__ == "__main__":
    main()
