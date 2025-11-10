import socket

def mod_exp(base, exp, mod):
    return pow(base, exp, mod)

def main():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(('localhost', 5000))
    print("Connected to User1 (actually MITM)")

    # Receive p and g from MITM (forwarded by User1)
    data = s.recv(1024).decode()
    p, g = map(int, data.split(","))
    print(f"Received parameters -> p={p}, g={g}")

    private_key = int(input("Enter your private key (User2): "))

    # Compute and send public key
    public_key = mod_exp(g, private_key, p)
    print(f"User2 Public Key: {public_key}")
    s.send(f"PUBLIC_KEY:{public_key}".encode())

    # Receive public key from the other side (actually MITM’s)
    data = s.recv(1024).decode()
    if "PUBLIC_KEY" in data:
        other_public = int(data.split(":")[1])
        print(f"Received Public Key: {other_public}")

        shared_secret = mod_exp(other_public, private_key, p)
        print(f"User2 Shared Secret: {shared_secret}")

    s.close()

if __name__ == "__main__":
    main()
