# Bitcoin Network Assignment 5

## Overview

This assignment explores the Bitcoin network, Bitcoin Core, peer-to-peer
communication, transaction handling, compact block filters, Merkle trees,
Bloom filters, and consensus validation.

The practical work was performed using Bitcoin Core on a local `regtest`
network. Two local Bitcoin nodes were used where required to demonstrate
peer-to-peer networking.

## Environment

- Bitcoin Core: 30.0.0
- Network: regtest
- Operating System: Ubuntu/WSL
- Primary Bitcoin node
- Secondary Bitcoin node
- Bitcoin Core RPC
- Bitcoin Core P2P networking
- Python 3.14.6
- Python package: pybloom-live
- jq

## Assignment Structure

```text
assignment-5-submission/
├── README.md
├── lab-text/
│   ├── lab1.txt
│   ├── lab2.txt
│   ├── lab3.txt
│   ├── lab4.txt
│   ├── lab5.txt
│   ├── lab6.txt
│   ├── lab7.txt
│   ├── lab8.txt
│   ├── lab9.txt
│   └── lab10.txt
├── code/
│   ├── merkle_verification.py
│   └── bloom_filter_demo.py
└── lab-notes.md
---
```
### Labs Completed

## Lab 1: Bitcoin Core Setup

Bitcoin Core was configured and run on the local regtest network.
The node was verified using Bitcoin Core RPC commands.

## Lab 2: Bitcoin Regtest and Blockchain Exploration

The regtest blockchain was inspected and blocks were generated locally.
Bitcoin Core RPC commands were used to examine blockchain information.

## Lab 3: Mempool Exploration

The Bitcoin mempool was explored using Bitcoin Core RPC commands.
Transactions and mempool-related information were examined.

## Lab 4: Compact Blocks

Compact block functionality was explored using two local regtest nodes.
The nodes were connected through the Bitcoin P2P network and peer
communication was observed.

## Lab 5: Compact Block Filters (BIP157/BIP158)

The basic block filter index was enabled and verified.

The following command confirmed that the filter index was synchronized:

bitcoin-cli -regtest getindexinfo

A block filter was then retrieved using:

bitcoin-cli -regtest getblockfilter <block_hash>

The experiment returned both filter data and a filter header.

## Lab 6: Merkle Tree Exploration

A block was inspected to obtain its Merkle root and transaction ID.

The block used in the experiment was at height 204.

Block hash:

183411e8337c0b1574059e10f68d1dc3ded03d2f111aad6953453491876c0f74

Merkle root:

56bca2b1782e6d50959253a33f1a85494c9b7944a511ece43f1563c057f88de0

Transaction ID:

56bca2b1782e6d50959253a33f1a85494c9b7944a511ece43f1563c057f88de0

A Python script was created to demonstrate Merkle-root calculation.

Script:

code/merkle_verification.py

## Lab 7: Bloom Filters (BIP37)

A Bloom filter was created using Python and the pybloom-live package.

The demonstration showed probabilistic membership testing using a
transaction ID.

The test produced:

Known TXID: True
Unknown TXID: False

The experiment also demonstrated that Bloom filters use a probabilistic
matching mechanism.

Script:

code/bloom_filter_demo.py

BIP37 Bloom filters were also discussed in relation to privacy because
clients could reveal information about the transactions or addresses
they were interested in.

## Lab 8: Observing Consensus Rules

A valid block was generated and its serialized hexadecimal representation
was obtained.

A copy of the block data was modified to corrupt the block.

The corrupted block was submitted using:

bitcoin-cli -regtest submitblock <corrupted_block>

Bitcoin Core returned:

high-hash

This demonstrated that the corrupted block did not satisfy the required
consensus proof-of-work condition and was rejected.

## Lab 9: Visualizing Peer Connections

Two local Bitcoin Core regtest nodes were connected.

Node 2 was configured to use P2P port 18447.

The connection was verified using:

bitcoin-cli -regtest getpeerinfo

The resulting peer information included:

addr: 127.0.0.1:18447
subver: /Satoshi:30.0.0/
inbound: false

The connection count was:

1

Network information showed:

connections: 1
connections_in: 0
connections_out: 1
networkactive: true

This demonstrated an outbound Bitcoin P2P connection between the two
local regtest nodes.

## Lab 10: Cleanup

Both Bitcoin Core nodes were stopped after completing the experiments.

The blockchain and Node 2 data were preserved rather than deleted so
that the experiments can be reproduced or verified later.

Key Learning Outcomes

Through these labs, I gained practical experience with:

Bitcoin Core
Bitcoin regtest
Bitcoin RPC commands
Blockchain inspection
Block and transaction data
Mempool concepts
Bitcoin P2P networking
Peer connections
Compact blocks
Compact block filters
BIP157/BIP158
Merkle trees
Merkle roots
Bloom filters
BIP37
Consensus validation
Proof-of-work validation
Python scripting for Bitcoin concepts
Local multi-node Bitcoin testing

### Conclusion

The assignment provided practical experience working with Bitcoin Core
and examining important components of the Bitcoin protocol.

Using a local regtest environment made it possible to safely generate
blocks, inspect transactions, establish connections between nodes,
experiment with filters, calculate Merkle structures, demonstrate
Bloom-filter behavior, and observe the rejection of invalid block data.

The experiments demonstrate how Bitcoin combines cryptographic data
structures, peer-to-peer networking, probabilistic filtering, and strict
consensus validation to maintain a consistent blockchain.