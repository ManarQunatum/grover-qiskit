# Grover’s Search Algorithm — Qiskit

This project demonstrates Grover’s quantum search algorithm for a small search space (N = 4).

## Overview
- 2 qubits
- 1 marked state (|11⟩)
- 1 Grover iteration
- Oracle + diffusion operator
- Simulation using Qiskit Aer

## Classical vs Quantum Search
Classical unstructured search requires O(N) queries.
Grover’s algorithm achieves a quadratic speedup with O(√N).

## Implementation Notes
- Oracle is hard-coded using a controlled-Z gate
- Diffusion operator is explicitly constructed
- Designed for educational and demonstrative purposes

## Limitations
- Small search space
- No noise modeling
- Single iteration only
