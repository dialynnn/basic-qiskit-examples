import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.circuit.library import MCXGate

"""
    Using https://arxiv.org/pdf/1907.09415 as a reference, the Deutsch-Jozsa circuit 
    is defined by an n-qubit system, which each qubits were initialized by a Hadamard
    gate, before passing through a phase oracle, and applying hadamard once more on 
    each qubit before being measured.
"""

# Oracles
def constant_zero_oracle(qc):
    pass  # f(x) = 0 for all x -> no phase flip = same value


def balanced_oracle(qc, mask):
    for i in mask:
        qc.z(i)  # Simply applies phase-oracle (-1)^f(x)


# Building the circuit
def build_deutsch_jozsa(n, oracle_type) -> QuantumCircuit:
    # Input qubit
    if isinstance(n, int) and n >= 2:
        qc = QuantumCircuit(n, n)
        for i in range(n):
            qc.h(i)
    else:
        raise Exception("n is not a valid input!")

    # Oracle(s)
    if oracle_type == "constant":
        constant_zero_oracle(qc)
    elif oracle_type == "balanced":
        balanced_oracle(qc, [0, 1, 2])  # w/ bitmask
    else:
        raise ValueError("Unknown oracle")

    # Final hadamard and measure
    for i in range(n):
        qc.h(i)  # Adding hadamard on every qubit
        qc.measure(i, i)  # And measure

    return qc


# Simulator
backend = AerSimulator()

def sanity_check(qc, label):
    tqc = transpile(qc, backend)
    result = backend.run(tqc, shots=1024).result()
    counts = result.get_counts()

    print(f"'{label}' counts:", counts)


# Main function + simulator
def main():
    qc_constant = build_deutsch_jozsa(5, "constant")
    qc_balanced = build_deutsch_jozsa(5, "balanced")
    
    print("Constant oracle circuit:")
    print(qc_constant.draw())

    print("\nBalanced phase-oracle circuit:")
    print(qc_balanced.draw(), "\n")

    # Simulating qc
    sanity_check(qc_constant, "constant")
    sanity_check(qc_balanced, "balanced")


if __name__ == "__main__":
    main()
