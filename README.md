# web3_commitment_budget

web3_commitment_budget is a very small CLI helper that estimates how many engineering weeks you might need for a Web3 project in the style of:

- an Aztec-style zk privacy rollup
- a Zama-style FHE compute stack
- a soundness-first protocol lab

The script does not connect to any blockchain or RPC. It is just a quick, opinionated way to turn a few complexity knobs into a rough engineering budget for implementation, proof work, and audits.


Repository contents

This repository intentionally contains only two files:

- app.py
- README.md


Concept

Different Web3 designs can feel very different in terms of required commitment:

- zk circuits over encrypted state (Aztec-inspired)
- fully homomorphic encrypted compute flows (Zama-inspired)
- heavy formal verification and soundness work (soundness-focused labs)

This tool takes a few simple inputs:

- circuits level (how complex your proving circuits are)
- FHE layers (how many places FHE shows up in the stack)
- formal level (how ambitious you are with proofs and verification)
- number of chains or rollups involved

Given a base style profile, it computes:

- a complexity score between 0 and 1
- a rigour score between 0 and 1
- an approximate breakdown of weeks for:
  - implementation
  - proof or research work
  - audits and review
- a total weeks estimate with a size label such as small, medium, large, or very_large

All numbers are purely illustrative and meant to structure conversations, not to replace real planning.


Installation

Requirements:

- Python 3.8 or newer

Steps:

1. Create a new GitHub repository with any name.
2. Place app.py and this README.md in the root of the repository.
3. Ensure the python command is available on your system.
4. No external libraries are required; the script uses only the Python standard library.


Usage

Run from the root of the repository.

Example: Aztec-style rollup with complex circuits but no FHE

python app.py --style aztec --circuits 8 --fhe 0 --formal 7 --chains 2

Example: Zama-style FHE stack with several encrypted layers

python app.py --style zama --circuits 7 --fhe 3 --formal 6 --chains 3

Example: soundness-first protocol with strong formal ambitions across two chains

python app.py --style soundness --circuits 5 --fhe 0 --formal 9 --chains 2

To integrate with dashboards or scripts, you can request JSON output:

python app.py --style aztec --circuits 8 --formal 7 --json


Output

The script prints:

- chosen style and a short note
- your input parameters
- a complexityScore and rigourScore between 0 and 1
- estimated weeks for implementation, proof work, and audit work
- totalWeeks and a projectSize label

In JSON mode it returns the same information as a single JSON object, including keys like style, styleName, complexityScore, rigourScore, implWeeks, proofWeeks, auditWeeks, totalWeeks, and projectSize.


Notes

- This tool does not model salaries, team composition, or calendar time.
- All heuristics are intentionally simple and biased toward caution for Aztec-like, Zama-like, and soundness-heavy designs.
- You can fork the repository and adjust the multipliers or add more styles to reflect your own view of the Web3 landscape.

