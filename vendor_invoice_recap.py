import pandas as pd
import os

print("🚀 FASE 2: Menghasilkan Data Invoice Penagihan dari Finansial Vendor...")

# Membaca data internal sebagai dasar, lalu memodifikasinya (mensimulasikan overbilling)
if not os.path.exists("data/internal_attendance.csv"):
    print("❌ Eror: Jalankan skrip Fase 1 terlebih dahulu!")
else:
    df_base = pd.read_csv("data/internal_attendance.csv")
    
    vendor_days = []
    for idx, row in df_base.iterrows():
        # Vendor sengaja menagih full 22 hari (fraud/human error) pada beberapa orang
        if row["Consultant_Name"] in ["Consultant-03", "Consultant-05", "Consultant-08"]:
            vendor_days.append(22) 
        else:
            vendor_days.append(int(row["Actual_Days_Worked"]))

    df_vendor = pd.DataFrame({
        "Invoice_No": [f"INV-VENDOR-2026-{i:03d}" for i in range(1, len(df_base) + 1)],
        "Consultant_Name": df_base["Consultant_Name"],
        "Invoiced_Days_by_Vendor": vendor_days,
        "Daily_Rate_IDR": df_base["Daily_Rate_IDR"]
    })
    df_vendor["Total_Vendor_Invoice_Amt"] = df_vendor["Invoiced_Days_by_Vendor"] * df_vendor["Daily_Rate_IDR"]

    # Simpan ke CSV
    df_vendor.to_csv("data/vendor_invoice.csv", index=False)
    print("✅ File 'data/vendor_invoice.csv' berhasil dibuat!")