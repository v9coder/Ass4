import socket, time

def mod_exp(base, exp, mod):
    return pow(base, exp, mod)

def main():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(('localhost', 5000))
    print("Connected to User2 (actually MITM)")

    p = int(input("Enter prime number p: "))
    g = int(input("Enter generator g: "))
    private_key = int(input("Enter your private key (User1): "))

    # Send p and g to the MITM
    s.send(f"{p},{g}".encode())
    time.sleep(0.2)  # slight pause to ensure message separation

    # Compute and send public key
    public_key = mod_exp(g, private_key, p)
    print(f"User1 Public Key: {public_key}")
    s.send(f"PUBLIC_KEY:{public_key}".encode())

    # Receive public key from the other side
    data = s.recv(1024).decode()
    if "PUBLIC_KEY" in data:
        other_public = int(data.split(":")[1])
        print(f"Received Public Key: {other_public}")

        shared_secret = mod_exp(other_public, private_key, p)
        print(f"User1 Shared Secret: {shared_secret}")

    s.close()

if __name__ == "__main__":
    main()
