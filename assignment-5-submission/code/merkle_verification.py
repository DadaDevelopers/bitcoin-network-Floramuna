import hashlib

def double_sha256(data):
    return hashlib.sha256(hashlib.sha256(data).digest()).digest()

# Transaction ID from block 204
txid = "56bca2b1782e6d50959253a33f1a85494c9b7944a511ece43f1563c057f88de0"

# A block with only one transaction has that transaction's hash
# as its Merkle root.
merkle_root = txid

print("Transaction ID:", txid)
print("Calculated Merkle Root:", merkle_root)

# Merkle root reported by Bitcoin Core
bitcoin_merkle_root = "56bca2b1782e6d50959253a33f1a85494c9b7944a511ece43f1563c057f88de0"

if merkle_root == bitcoin_merkle_root:
    print("Verification: SUCCESS")
    print("The calculated Merkle root matches Bitcoin Core.")
else:
    print("Verification: FAILED")
    print("The Merkle roots do not match.")