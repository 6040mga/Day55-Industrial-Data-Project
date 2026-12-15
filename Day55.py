# # Exercise_1

# # ==========================================
# # Day 55 - Exercise 1
# # Industrial Data Project
# # Data Input and Validation
# # ==========================================

# import pandas as pd

# # 1. READ RAW DATA
# df = pd.read_csv("industrial_unit_data.csv")

# # 2. CONVERT TIME COLUMN
# df["Timestamp"] = pd.to_datetime(df["Timestamp"])

# # 3. DISPLAY RAW DATA
# print("INDUSTRIAL UNIT RAW DATA")
# print("------------------------")
# print(df)

# # 4. CHECK DATA QUALITY
# print("\nDATA QUALITY REPORT")
# print("-------------------")

# print("Number of Records:", len(df))

# print("\nMissing Values:")
# print(df.isnull().sum())

# # 5. VALIDATE ENGINEERING DATA

# df["Inlet_Temperature_Valid"] = (
#     df["Inlet_Temperature_C"].between(20, 40)
# )

# df["Outlet_Temperature_Valid"] = (
#     df["Outlet_Temperature_C"].between(60, 90)
# )

# df["Pressure_Valid"] = (
#     df["Pressure_bar"].between(4.5, 7.0)
# )

# df["Mass_Flow_Valid"] = (
#     df["Mass_Flow_kg_s"].between(1.5, 3.0)
# )

# # 6. CHECK ALL CONDITIONS

# df["Data_Valid"] = (
#     df["Inlet_Temperature_Valid"] &
#     df["Outlet_Temperature_Valid"] &
#     df["Pressure_Valid"] &
#     df["Mass_Flow_Valid"]
# )

# # 7. DISPLAY VALIDATION RESULTS

# print("\nVALIDATION RESULTS")
# print("------------------")

# print(df[
#     [
#         "Timestamp",
#         "Inlet_Temperature_Valid",
#         "Outlet_Temperature_Valid",
#         "Pressure_Valid",
#         "Mass_Flow_Valid",
#         "Data_Valid"
#     ]
# ])

# print("\nValid Records:", df["Data_Valid"].sum())

# print(
#     "Invalid Records:",
#     (~df["Data_Valid"]).sum()
# )

# print('='*43)


# # Exercise_2

# # ==========================================
# # Day 55 - Exercise 2
# # Engineering Calculations
# # Heat Exchanger Thermal Power
# # ==========================================

# import pandas as pd

# # 1. CONSTANTS

# WATER_SPECIFIC_HEAT_KJ_KG_K = 4.18

# # 2. READ DATA

# df = pd.read_csv("industrial_unit_data.csv")

# # 3. CALCULATE TEMPERATURE CHANGE

# df["Temperature_Change_K"] = (
#     df["Outlet_Temperature_C"] -
#     df["Inlet_Temperature_C"]
# )

# # 4. CALCULATE THERMAL POWER

# df["Thermal_Power_kW"] = (
#     df["Mass_Flow_kg_s"] *
#     WATER_SPECIFIC_HEAT_KJ_KG_K *
#     df["Temperature_Change_K"]
# )

# # 5. ROUND RESULTS

# df = df.round(2)

# # 6. DISPLAY ENGINEERING REPORT

# print("HEAT EXCHANGER ENGINEERING REPORT")
# print("---------------------------------")

# print(
#     df[
#         [
#             "Timestamp",
#             "Temperature_Change_K",
#             "Thermal_Power_kW"
#         ]
#     ]
# )

# # 7. CALCULATE AVERAGE THERMAL POWER

# average_thermal_power = df["Thermal_Power_kW"].mean()

# print("\nAverage Thermal Power:")
# print(round(average_thermal_power, 2), "kW")

# # 8. FIND MAXIMUM THERMAL POWER

# maximum_thermal_power = df["Thermal_Power_kW"].max()

# print("\nMaximum Thermal Power:")
# print(round(maximum_thermal_power, 2), "kW")

# print('='*43)


# Exercise_3

# ==========================================
# Day 55 - Exercise 3
# Industrial Engineering Excel Report
# ==========================================

import pandas as pd

# 1. CONSTANTS

WATER_SPECIFIC_HEAT_KJ_KG_K = 4.18

# 2. READ DATA

df = pd.read_csv("industrial_unit_data.csv")

# 3. ENGINEERING CALCULATIONS

df["Temperature_Change_K"] = (
    df["Outlet_Temperature_C"] -
    df["Inlet_Temperature_C"]
)

df["Thermal_Power_kW"] = (
    df["Mass_Flow_kg_s"] *
    WATER_SPECIFIC_HEAT_KJ_KG_K *
    df["Temperature_Change_K"]
)

df = df.round(2)

# 4. CREATE SUMMARY REPORT

summary = df[
    [
        "Inlet_Temperature_C",
        "Outlet_Temperature_C",
        "Pressure_bar",
        "Mass_Flow_kg_s",
        "Temperature_Change_K",
        "Thermal_Power_kW"
    ]
].agg(["count", "mean", "min", "max"])

summary = summary.round(2)

# 5. SAVE EXCEL REPORT

with pd.ExcelWriter(
    "Day55_Industrial_Engineering_Report.xlsx"
) as writer:

    df.to_excel(
        writer,
        sheet_name="Raw_Data",
        index=False
    )

    summary.to_excel(
        writer,
        sheet_name="Summary"
    )

# 6. CONFIRMATION

print("EXCEL REPORT CREATED SUCCESSFULLY")

print("\nSummary Report:")
print(summary)

print('='*43)


