import pandas as pd
import numpy as np
import os

print("🚀 FASE 3: Menjalankan Mesin Rekonsiliasi Otomatis (Audit Budget)...")

file_internal = "data/internal_attendance.csv"
file_vendor = "data/vendor_invoice.csv"

if not os.path.exists(file_internal) or not os.path.exists(file_vendor):
    print("❌ Eror: Pastikan file Fase 1 dan Fase 2 sudah di-generate di folder 'data/'!")
else:
    # 1. Load Data Lintas Pihak
    df_internal = pd.read_csv(file_internal)
    df_vendor = pd.read_csv(file_vendor)

    # 2. Rekonsiliasi Menggunakan Fungsi Merge
    df_recon = pd.merge(
        df_internal[["Consultant_Name", "Role", "Actual_Days_Worked", "Total_Internal_Cost"]], 
        df_vendor[["Consultant_Name", "Invoice_No", "Invoiced_Days_by_Vendor", "Total_Vendor_Invoice_Amt"]], 
        on="Consultant_Name", 
        how="left"
    )

    # 3. Hitung Deviasi Anggaran (Variance & Leakage Detection)
    df_recon["Man_Days_Variance"] = df_recon["Invoiced_Days_by_Vendor"] - df_recon["Actual_Days_Worked"]
    df_recon["Overbilling_Loss_IDR"] = df_recon["Total_Vendor_Invoice_Amt"] - df_recon["Total_Internal_Cost"]

    # 4. Aturan SOP Audit Otomatis
    df_recon["Audit_Status"] = np.where(
        df_recon["Overbilling_Loss_IDR"] > 0, 
        "🚨 REJECT (Overbilled)", 
        "✅ APPROVE (Matched)"
    )

    # =======================================================================
    # 5. OUTPUT DASHBOARD UTAMA MANAJEMEN TI & FINANCE
    # =======================================================================
    print("\n" + "="*125)
    print("                          IT PMO & FINANCE - LAPORAN REKONSILIASI TIMESHEET VENDOR TI")
    print("="*125)
    print(df_recon[[
        "Consultant_Name", "Role", "Actual_Days_Worked", "Invoiced_Days_by_Vendor", 
        "Man_Days_Variance", "Overbilling_Loss_IDR", "Audit_Status"
    ]].to_string(index=False))

    total_leakage = df_recon["Overbilling_Loss_IDR"].sum()
    print("\n" + "="*125)
    print(f"📢 [KESIMPULAN AUDIT BUDGET CONTROLLER]:")
    print(f"Total kebocoran anggaran TI yang BERHASIL DISELAMATKAN bulan ini: **Rp {total_leakage:,}**")
    print("Rekomendasi Tindakan: Tahan Invoice dengan status REJECT. Kirimkan log penyimpangan ini ke vendor untuk revisi.")
    print("="*125)