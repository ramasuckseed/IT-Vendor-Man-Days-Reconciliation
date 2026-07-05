# 🚀 IT Vendor Man-Days Reconciliation Pipeline

Proyek ini adalah sebuah solusi otomatisasi berbasis **Python (Pandas)** yang dirancang untuk mengatasi salah satu risiko kebocoran anggaran terbesar di divisi Teknologi Informasi (TI) korporat atau perbankan: **Overbilling (Kelebihan Tagihan) Hari-Kerja Konsultan Outsource**.

---

## 📌 Latar Belakang Masalah (Business Case)
Di perusahaan skala besar, tim TI sering menyewa tenaga ahli (*Software Engineer, Data Scientist, DevOps*) dari pihak ketiga. Vendor menagih biaya berdasarkan jumlah hari kerja riil yang dikalikan dengan tarif harian (*Daily Rate*). 

**Tantangan Nyata di Lapangan:**
* Vendor sering mengirimkan invoice global yang tidak akurat (human error/sengaja menaikkan hari kerja).
* Tim Finance konvensional menghabiskan puluhan jam mencocokkan log absensi internal (Jira/Timesheet) secara manual di Excel, yang sering kali berujung *freeze/crash* jika datanya masif.

Proyek ini memisahkan proses kerja menjadi **3 Fase Modular** untuk menyimulasikan arsitektur data real-time di perusahaan.

---

## 📁 Struktur Proyek
```text
📁 it-budget-control-automation/
│
├── 📄 1_generate_internal_attendance.py  # Fase 1: Sistem Absensi IT (Jira Log)
├── 📄 2_generate_vendor_invoice.py        # Fase 2: File Tagihan Masuk Vendor
├── 📄 3_run_reconciliation_pipeline.py    # Fase 3: Mesin Audit & Rekonsiliasi
└── 📁 data/                               # Penyimpanan File Data (CSV)
