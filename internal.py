import pandas as pd
import numpy as np
import os

print("🚀 FASE 1: Menghasilkan Data Absensi Internal IT (Jira Timesheet)...")
np.random.seed(88)

# Pastikan folder data tersedia
os.makedirs("data", exist_ok=True)

rate_card = {
    "Senior Java Developer": 2_500_000,
    "Data Scientist": 2_800_000,
    "QA Automation Engineer": 1_800_000,
    "DevOps Specialist": 3_000_000
}

n_consultants = 10
consultant_names = [f"Consultant-{i:02d}" for i in range(1, n_consultants + 1)]
roles = np.random.choice(list(rate_card.keys()), n_consultants)

internal_logs = []
for name, role in zip(consultant_names, roles):
    actual_days_worked = int(np.random.randint(16, 21)) # Absensi riil: 16-20 hari kerja
    internal_logs.append({
        "Consultant_Name": name,
        "Role": role,
        "Actual_Days_Worked": actual_days_worked,
        "Daily_Rate_IDR": rate_card[role]
    })

df_internal = pd.DataFrame(internal_logs)
df_internal["Total_Internal_Cost"] = df_internal["Actual_Days_Worked"] * df_internal["Daily_Rate_IDR"]

# Simpan ke CSV
df_internal.to_csv("data/internal_attendance.csv", index=False)
print("✅ File 'data/internal_attendance.csv' berhasil dibuat!")