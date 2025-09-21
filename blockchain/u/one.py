import hashlib
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from collections import defaultdict


def F(key, data):
    return hashlib.sha256(key.encode() + data.encode()).hexdigest()

def G(key, data):
    return hashlib.sha256(key.encode() + data.encode()).hexdigest()

def H(data):
    return int(hashlib.sha256(data.encode()).hexdigest(), 16)

def Hprime(data):
    return int(hashlib.sha256(data.encode()).hexdigest(), 16)

def Accumulation(X):
    return sum(X)

def Enc(key, data):
    cipher = AES.new(key, AES.MODE_ECB)
    padded_data = data + (16 - len(data) % 16) * ' '  
    return cipher.encrypt(padded_data.encode()).hex()

def Build(K, KR, DB):
    I = {}  # Indexes
    T = {}  # Trapdoor states
    S = {}  # Set hashes

    for R, v in DB.items():
        for i in range(1, len(v) + 1):
            cti = v[:i-1] + v[i-1] + str(v[i-1] < v[i-1])
            DB[R] = cti

    for w in DB.values():
        t0 = get_random_bytes(16).hex()

        T[w] = (t0, 0)

        G1 = G(K, w + "1")
        G2 = G(K, w + "2")
        c = 0

        h = H("")

        for R in DB:
            if DB[R] == w:
                l = F(G1, t0 + str(c))

                # Step 13: Generate d using F and encrypt R
                d = F(G2, t0 + str(c)) ^ int(Enc(KR, R), 16)

                # Step 14: Put l and d into the index I
                I[l] = d
                c += 1

                # Step 15: Update hash h
                h += H(Enc(KR, R))

        S[t0 + "0" + G1 + G2] = h

    X = []  # List of primes
    for g, h in S.items():
        x = Hprime(g + str(h))
        X.append(x)

    Ac = Accumulation(X)

    send_to_cloud(I, X, Ac)
    send_to_blockchain(Ac)

    send_to_data_user(K, KR, T)

def send_to_cloud(I, X, Ac):
    print("Sending data to the cloud...")
    print("Indexes:", I)
    print("Primes:", X)
    print("Accumulation:", Ac)

def send_to_blockchain(Ac):
    print("Sending Accumulation to the blockchain...")
    print("Accumulation:", Ac)

def send_to_data_user(K, KR, T):
    print("Sending keys and trapdoor states to the data user...")
    print("PRF key:", K)
    print("Encryption key:", KR)
    print("Trapdoor states:", T)

# Example usage
K = "PRF_KEY"
KR = get_random_bytes(16)
DB = {
    "R1": "value1",
    "R2": "value2"
}

Build(K, KR, DB)