# Thermoelectric Generator (TEG) Simulation for Motorbike Exhaust Heat Recovery

This project simulates the voltage and power output of a Thermoelectric Generator (TEG) installed on a motorbike exhaust system under varying temperature conditions.

## 🔍 Purpose

To explore the potential of energy recovery from motorbike exhaust using thermoelectric technology by:
- Simulating TEG performance at different exhaust temperatures.
- Visualizing voltage and power output trends.
- Supporting eco-friendly innovations in small vehicle energy systems.

## 🛠️ Built With

- **Python**
- **Libraries**:
  - `numpy` – numerical calculations
  - `matplotlib` – data visualization
  - `pandas` – data handling (optional, depending on implementation)

## 📈 Application

- **Field**: Renewable energy and waste heat recovery
- **Scenario**: Motorbike engine exhaust system
- **Goal**: Demonstrate how TEGs can convert waste heat into usable electrical energy

## 📊 Simulation Description

- Assumes a fixed Seebeck coefficient (S), internal resistance (R), and a range of hot-side exhaust temperatures.
- Calculates voltage output (V = S × ΔT) and power output (P = V² / (4 × R)).
- Visualizes how varying exhaust temps affect output efficiency.

## 📁 Files

- `teg_simulation.py`: Main simulation script
- `README.md`: Project overview and guide
- (Optional) `data/`: Folder for real exhaust temperature readings or testing logs

## 🚀 How to Run

```bash
git clone https://github.com/yourusername/teg-simulation.git
cd teg-simulation
python teg_simulation.py
