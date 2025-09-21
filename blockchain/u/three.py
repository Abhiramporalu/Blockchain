import hashlib
import random

# Assuming F, G functions are defined elsewhere
# Dummy functions for the sake of example:

def F(key, data):
    return hashlib.sha256(key.encode() + data.encode()).hexdigest()

def G(key, data):
    return hashlib.sha256(key.encode() + data.encode()).hexdigest()

def Search(K, KR, pk, v, mc, T):
    # Initialize W depending on the matching condition (mc)
    if mc in {">", "<"}:
        W = []
        for i in range(1, len(v) + 1):
            # Step 4: Create tki as per the pseudocode
            tki = v[:i-1] + v[i-1] + mc
            W.append(tki)
        # Step 5: Randomly shuffle tki values
        random.shuffle(W)
    else:
        W = [v]

    sts = []  # List for search tokens

    for w in W:
        if w in T:
            # Step 12: Retrieve the trapdoor and counter j from T
            tj, j = T[w]

            # Step 13: Generate PRFs G1 and G2
            G1 = G(K, w + "1")
            G2 = G(K, w + "2")

            # Step 14: Add the search token to sts
            sts.append((tj, j, G1, G2))

    # Step 15: Simulate sending sts and payment to the blockchain
    send_to_blockchain(sts)

def send_to_blockchain(sts):
    print("Sending search tokens and payment to the blockchain...")
    print("Search Tokens:", sts)

# Example usage
K = "PRF_KEY"
KR = "ENCRYPTION_KEY"  # Placeholder, not used in this algorithm
pk = "PUBLIC_KEY"  # Placeholder, not used in this algorithm
v = "search_value"
mc = ">"  # Example of matching condition
T = {
    "search_value1": ("trapdoor1", 0),
    "search_value2": ("trapdoor2", 1)
}

Search(K, KR, pk, v, mc, T)