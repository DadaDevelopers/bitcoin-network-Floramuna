from pybloom_live import BloomFilter

# Create a Bloom filter
bf = BloomFilter(capacity=1000, error_rate=0.001)

# Add an example transaction ID
txid = "3589aa31b9ca2ceb9d822a3af4eeea9ad8de1f7332a1504a194aafcb7996ffa9"

bf.add(txid)

print("Bloom Filter Demonstration")
print("--------------------------")

print("Added transaction ID:")
print(txid)

print("\nBloom filter bit array:")
print(bf.bitarray)

print("\nMembership Tests")

print("Known TXID:", txid in bf)

unknown_txid = "0000000000000000000000000000000000000000000000000000000000000000"

print("Unknown TXID:", unknown_txid in bf)