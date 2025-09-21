import hashlib
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from collections import defaultdict

# Assuming F, G, H, Hprime, Accumulation, and πsk functions are defined elsewhere
# Dummy functions for the sake of example:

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
    padded_data = data + (16 - len(data) % 16) * ' '  # PKCS7 padding
    return cipher.encrypt(padded_data.encode()).hex()

def πsk(t):
    # Dummy inverse permutation function
    return t[::-1]  # Reversing as an example

def Insert(K, KR, sk, DB_plus, T, S, I, X):
    X_plus = []  # List for new primes to add

    for R, v in DB_plus.items():
        for i in range(1, len(v) + 1):
            # Step 3: Simulating the creation of cti
            cti = v[:i-1] + v[i-1] + str(v[i-1] < v[i-1])
            DB_plus[R] = cti

    for w in DB_plus.values():
        # Step 7: Generate PRFs G1 and G2
        G1 = G(K, w + "1")
        G2 = G(K, w + "2")
        c = 0

        if w not in T:
            # Step 9: Initialize hash h
            h = H("")

            # Step 10: Randomly generate a trapdoor t and set j to 0
            t = get_random_bytes(16).hex()
            j = 0

            # Step 11: Store trapdoor in T
            T[w] = (t, j)
        else:
            # Step 13: Retrieve existing trapdoor and counter j
            t, j = T[w]

            # Step 14: Pop the corresponding value from S
            h = S.pop(t + str(j) + G1 + G2, 0)

            # Step 15: Update trapdoor t using inverse permutation
            t = πsk(t)
            j += 1

            # Step 16: Update T with the new values
            T[w] = (t, j)

        for R in DB_plus:
            if DB_plus[R] == w:
                # Step 18: Generate l using F
                l = F(G1, t + str(c))

                # Step 19: Generate d using F and encrypt R
                d = F(G2, t + str(c)) ^ int(Enc(KR, R), 16)

                # Step 20: Put l and d into the index I
                I[l] = d
                c += 1

                # Step 21: Update hash h
                h += H(Enc(KR, R))

        # Step 22: Store the result in S
        S[t + str(j) + G1 + G2] = h

        # Step 23: Compute x+ using Hprime and add to X+
        x_plus = Hprime(t + str(j) + G1 + G2 + str(h))
        X_plus.append(x_plus)

    # Step 24: Update X by adding X+
    X.update(X_plus)

    # Step 25: Accumulation of X
    Ac = Accumulation(X)

    # Simulating sending data to the cloud and blockchain
    send_to_cloud(I, X, Ac)
    send_to_blockchain(Ac)

    # Step 28: Send updated T to the data user
    send_to_data_user(T)

def send_to_cloud(I, X, Ac):
    print("Sending updated data to the cloud...")
    print("Updated Indexes:", I)
    print("Updated Primes:", X)
    print("Accumulation:", Ac)

def send_to_blockchain(Ac):
    print("Sending updated Accumulation to the blockchain...")
    print("Accumulation:", Ac)

def send_to_data_user(T):
    print("Sending updated trapdoor states to the data user...")
    print("Updated Trapdoor states:", T)

# Example usage
K = "PRF_KEY"
KR = get_random_bytes(16)
sk = "SECRET_KEY"
DB_plus = {
    "R3": "value3",
    "R4": "value4"
}
T = {}
S = {}
I = {}
X = set()

Insert(K, KR, sk, DB_plus, T, S, I, X)      