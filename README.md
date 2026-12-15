
# Industrial Data Analysis Project

## 1. Project Overview

This project performs industrial process data analysis using Python. It focuses on analyzing heat exchanger operating data and calculating thermal power.

## 2. Project Objectives

- Read industrial process data from CSV files.
- Check data quality and validity.
- Calculate temperature difference.
- Calculate thermal power.
- Generate engineering reports.

## 3. Project Structure

```text
Day55-Industrial-Data-Project/
│
├── data/
│   └── industrial_unit_data.csv
│
├── src/
│   └── Day55.py
│
├── reports/
│
├── docs/
│
└── README.md
```

## 4. Technologies Used

- Python
- Pandas
- Git
- GitHub
- Excel

## 5. Engineering Calculations

**Temperature Difference:**

ΔT = T_out - T_in

**Thermal Power:**

Q = ṁ × Cp × ΔT

Where:

- Q: Thermal Power (kW)
- ṁ: Mass Flow Rate (kg/s)
- Cp: Specific Heat Capacity (kJ/kg.K)
- ΔT: Temperature Difference (K)

For water:

Cp = 4.18 kJ/(kg.K)

## 6. How to Run the Project

Run the following command from the project root directory:

```bash
python src/Day55.py
```

## 7. Data Source

The project uses industrial process data stored in:

```text
data/industrial_unit_data.csv
```

## 8. Author

6040mga
