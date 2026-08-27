
```markdown
# Bitcoin Network Assignment 5 — Lab Notes

## Lab 1 — Bitcoin Core Setup

### Observations

Bitcoin Core was successfully configured and executed using the local
`regtest` network.

The Bitcoin CLI was used to communicate with the node through RPC.

### Findings

The `regtest` network provides a controlled environment for Bitcoin
development and testing.

It allows blocks to be generated locally without using real Bitcoin or
interacting with the mainnet.

The successful RPC communication confirmed that the Bitcoin Core node
was functioning correctly.

---

## Lab 2 — Blockchain Exploration

### Observations

The blockchain was inspected using Bitcoin Core RPC commands.

Information such as block height, best block hash, difficulty,
chainwork, and synchronization status was retrieved.

### Findings

The `getblockchaininfo` RPC provides useful information about the
current state of the blockchain.

Using regtest made it possible to generate and inspect blocks quickly.

This provided a practical understanding of how Bitcoin Core maintains
blockchain state.

---

## Lab 3 — Mempool Exploration

### Observations

Bitcoin Core RPC commands were used to inspect the transaction mempool.

The mempool contains valid transactions that have been accepted by the
node but have not yet been included in a block.

### Findings

The mempool acts as temporary storage for unconfirmed transactions.

Transactions can remain in the mempool until they are included in a
mined block.

The experiment provided a practical understanding of the relationship
between unconfirmed transactions and confirmed blockchain data.

---

## Lab 4 — Compact Blocks

### Observations

Two local Bitcoin Core regtest nodes were used to explore compact block
communication.

The nodes were configured to use separate ports and were connected
through the Bitcoin peer-to-peer network.

Peer information was inspected using Bitcoin Core RPC commands.

### Findings

Compact blocks are designed to reduce the amount of transaction data
that needs to be transmitted between peers.

When a receiving node already has transactions from a block, it can
reconstruct the block using information from its mempool.

The experiment also demonstrated the importance of peer-to-peer
connections in Bitcoin.

---

## Lab 5 — Compact Block Filters

### Observations

The basic block filter index was enabled using:

```bash
bitcoind -regtest -blockfilterindex=1 -fallbackfee=0.00001000 -daemon
```
The index was checked using:
```bash
bitcoin-cli -regtest getindexinfo
```
The result showed that the basic block filter index was synchronized.

A block filter was retrieved using:

```bash
bitcoin-cli -regtest getblockfilter <block_hash>
```
The response contained filter data and a filter header.

### Findings

Compact block filters allow clients to determine whether a block may
contain data relevant to them without downloading the complete block.

BIP157 and BIP158 provide a modern filtering approach for lightweight
clients.

This approach improves privacy compared with the older Bloom-filter
based approach used by BIP37.

## Lab 6 — Merkle Tree Exploration

### Observations

The best block hash was obtained using:
```bash
bitcoin-cli -regtest getbestblockhash

The resulting block hash was:

183411e8337c0b1574059e10f68d1dc3ded03d2f111aad6953453491876c0f74

The block was inspected using:
```bash
bitcoin-cli -regtest getblock $BLOCK_HASH true

The block was at height 204.

The Merkle root was:

56bca2b1782e6d50959253a33f1a85494c9b7944a511ece43f1563c057f88de0

The block contained one transaction:

56bca2b1782e6d50959253a33f1a85494c9b7944a511ece43f1563c057f88de0
```

### Findings

A Merkle tree combines transaction hashes until a single hash, called
the Merkle root, represents the transactions in the block.

Because the block used in this experiment contained only one
transaction, the transaction ID was also the Merkle root.

A Python script was created to demonstrate the double-SHA256 hashing
process used when calculating Merkle roots.

The script is stored at:

code/merkle_verification.py

## Lab 7 — Bloom Filters (BIP37)

### Observations

Python 3.14.6 was used for the Bloom-filter demonstration.

The pybloom-live package was installed successfully using:
```bash 
python -m pip install pybloom-live
```

The demonstration script was executed from the assignment's code
directory.

The output included:

Bloom Filter Demonstration
--------------------------

Added transaction ID:
3589aa31b9ca2ceb9d822a3af4eeea9ad8de1f7332a1504a194aafcb7996ffa9

Membership Tests

Known TXID: True
Unknown TXID: False

### Findings

A Bloom filter is a probabilistic data structure used for membership
testing.

The demonstration showed that the known transaction ID returned
True, while the unknown transaction ID returned False.

Bloom filters can produce false positives because of their probabilistic
nature, but they are designed to avoid false negatives when correctly
used.

BIP37 Bloom filters have privacy weaknesses because lightweight clients
can reveal information about the transactions or addresses they are
interested in.

The demonstration script is stored at:

code/bloom_filter_demo.py

## Lab 8 — Observing Consensus Rules

### Observations

A new block was generated at height 205.

The block hash was:

033e21a02af2dca67425fb3317d0f81d5ab0e10809e1d9ef9d3a86d6a77f7aba

The block was inspected using Bitcoin Core and its raw serialized
representation was obtained.

A copy of the valid block data was created and modified.

One hexadecimal character was changed to intentionally corrupt the
block.

The corrupted block was submitted using:

bitcoin-cli -regtest submitblock "$(cat ~/tmp/corrupted_block.txt)"

Bitcoin Core returned:

high-hash

### Findings

The corrupted block was rejected because modifying the block changed
its hash.

The resulting hash no longer satisfied the proof-of-work requirement
for the regtest chain.

The high-hash response demonstrated that Bitcoin Core validates block
data against consensus rules before accepting it.

This experiment showed that even a small modification to block data can
make a block invalid.

## Lab 9 — Visualizing Peer Connections

### Observations

The primary node initially had no peer connections.

Network activity was enabled using:
```bash
bitcoin-cli -regtest setnetworkactive true
```
Node 2 was then started using:
```bash
bitcoind -regtest -datadir=$HOME/bitcoin-node2 -port=18447 -rpcport=18446 -daemon
```
The P2P port was verified using:
```bash
ss -lntp | grep 18447
```
Node 2 was confirmed to be listening on port 18447.

The primary node was connected to Node 2 using:
```bash
bitcoin-cli -regtest addnode 127.0.0.1:18447 onetry
```
Peer information was then checked using:
```bash
bitcoin-cli -regtest getpeerinfo | jq '[.[] | {addr, subver, inbound}]'
```
The result was:

[
  {
    "addr": "127.0.0.1:18447",
    "subver": "/Satoshi:30.0.0/",
    "inbound": false
  }
]

The connection count was checked using:
```bash
bitcoin-cli -regtest getconnectioncount
```
The result was:

1

Network information showed:

networkactive: true
connections: 1
connections_in: 0
connections_out: 1

### Findings

The experiment successfully demonstrated a Bitcoin P2P connection
between two local regtest nodes.

The peer address was:

127.0.0.1:18447

The peer was running Bitcoin Core version:

30.0.0

The value:

inbound: false

showed that the primary node initiated the connection.

The connection was therefore an outbound connection.

This demonstrated how Bitcoin nodes establish and maintain
peer-to-peer connections.

## Lab 10 — Cleanup
### Observations

After completing the experiments, the Bitcoin Core nodes were stopped.

The primary node was stopped using:
```bash
bitcoin-cli -regtest stop
```
Node 2 was stopped using:
```bash
bitcoin-cli -datadir=$HOME/bitcoin-node2 -regtest -rpcport=18446 stop
```
The running Bitcoin processes could be checked using:
```bash
ps aux | grep '[b]itcoind'
```

### Findings

Both Bitcoin Core nodes could be safely stopped after completing the
experiments.

The blockchain data was intentionally preserved instead of deleting
the regtest directory.

Node 2 was also preserved so that the multi-node environment can be
started again if additional testing or verification is required.