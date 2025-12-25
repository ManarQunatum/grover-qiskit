
from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

def grover_search():
    # Create a 2-qubit quantum circuit with 2 classical bits
    qc = QuantumCircuit(2, 2)

    # Step 1: Superposition
    qc.h([0, 1])

    # Step 2: Oracle for |11>
    qc.cz(0, 1)

    # Step 3: Diffusion operator
    qc.h([0, 1])
    qc.x([0, 1])
    qc.h(1)
    qc.cx(0, 1)
    qc.h(1)
    qc.x([0, 1])
    qc.h([0, 1])

    # Step 4: Measurement
    qc.measure([0, 1], [0, 1])

    # Run simulation
    backend = Aer.get_backend("qasm_simulator")
    job = backend.run(qc, shots=1024)
    result = job.result()
    counts = result.get_counts()

    # Print results
    print("Measurement results:", counts)

    # Save histogram as image (optional)
    fig = plot_histogram(counts)
    fig.savefig("grover_histogram.png")
    print("Histogram saved as grover_histogram.png")

if __name__ == "__main__":
    grover_search()
