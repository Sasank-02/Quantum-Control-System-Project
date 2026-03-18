# Quantum Control System
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import numpy as np
import matplotlib.pyplot as plt

# Pulse imports
from qiskit import pulse
from qiskit.pulse import DriveChannel
from qiskit.pulse.library import Gaussian

# =====================================================
# 1. QUANTUM CIRCUIT MODULE
# =====================================================

def create_bell_state():
    qc = QuantumCircuit(2)
    qc.h(0)
    qc.cx(0, 1)
    qc.measure_all()
    return qc

def create_superposition():
    qc = QuantumCircuit(1)
    qc.h(0)
    qc.measure_all()
    return qc

# =====================================================
# 2. SIMULATION ENGINE
# =====================================================

def simulate_circuit(qc, shots=1024):
    simulator = AerSimulator()
    job = simulator.run(qc, shots=shots)
    result = job.result()
    return result.get_counts()

# =====================================================
# 3. VISUALIZATION MODULE
# =====================================================

def visualize_histogram(counts, title):
    print(f"\n {title} Results:", counts)
    plot_histogram(counts)
    plt.title(title)
    plt.show()

def visualize_pulse_waveform():
    time = np.arange(0, 128)
    sigma = 16
    center = 64
    amp = 0.5

    pulse_wave = amp * np.exp(-((time - center) ** 2) / (2 * sigma ** 2))

    plt.plot(time, pulse_wave)
    plt.title("Gaussian Pulse (Hardware Control Signal)")
    plt.xlabel("Time")
    plt.ylabel("Amplitude")
    plt.show()

# =====================================================
# 4. EXPERIMENT AUTOMATION MODULE
# =====================================================

def run_experiments():
    experiments = {
        "Bell State": create_bell_state(),
        "Superposition": create_superposition()
    }

    results = {}

    for name, circuit in experiments.items():
        print(f"\n Running Experiment: {name}")
        counts = simulate_circuit(circuit)
        results[name] = counts
        visualize_histogram(counts, name)

    return results

# =====================================================
# 5. PULSE-LEVEL CONTROL MODULE (ADVANCED)
# =====================================================

def create_pulse_schedule():
    print("\n Creating Pulse Schedule...")

    with pulse.build(name="quantum_control_pulse") as schedule:
        
        gaussian_pulse = Gaussian(
            duration=128,
            amp=0.5,
            sigma=16
        )
        
        pulse.play(gaussian_pulse, DriveChannel(0))

    print("\n Pulse Schedule Created:")
    print(schedule)

    return schedule

# =====================================================
# 6. MAIN CONTROLLER
# =====================================================

def main():
    print("\n Quantum Control System Started ")

    # Step 1: Run Circuit-Level Experiments
    results = run_experiments()

    # Step 2: Generate Pulse-Level Control
    schedule = create_pulse_schedule()

    # Step 3: Visualize Pulse Signal
    visualize_pulse_waveform()

    print("\n All Tasks Completed Successfully!")

# =====================================================
# ENTRY POINT
# =====================================================

if __name__ == "__main__":
    main()