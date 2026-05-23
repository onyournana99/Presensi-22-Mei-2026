data_mahasiswa = [
    ["Andi",  "Tinggi",  "Lengkap"],
    ["Budi",  "Rendah",  "Tidak Lengkap"],
    ["Citra", "Tinggi",  "Tidak Lengkap"],
    ["Deni",  "Rendah",  "Lengkap"],
    ["Eka",   "Tinggi",  "Lengkap"],
    ["Fatur",   "Rendah",  "Lengkap"], #====data mahasiswa baru=====#
]
LEBAR = 50

WARNA = {
    "reset"  : "\033[0m",
    "bold"   : "\033[1m",
    "hijau"  : "\033[92m",
    "merah"  : "\033[91m",
    "kuning" : "\033[93m",
    "cyan"   : "\033[96m",
    "putih"  : "\033[97m",
    "abu"    : "\033[90m",
}

def warna(teks, *kode):
    prefix = "".join(WARNA.get(k, "") for k in kode)
    return f"{prefix}{teks}{WARNA['reset']}"

def garis(karakter="─", lebar=LEBAR, warna_kode="abu"):
    print(warna(karakter * lebar, warna_kode))

def cetak_judul(teks, karakter="═", warna_kode="cyan"):
    print(warna(karakter * LEBAR, warna_kode))
    print(warna(teks.center(LEBAR), warna_kode, "bold"))
    print(warna(karakter * LEBAR, warna_kode))

def klasifikasi(kehadiran, tugas):
    if kehadiran == "Tinggi":
        status = "Aktif"
        keterangan = "Mahasiswa Disiplin" if tugas == "Lengkap" else "-"
    else:
        status = "Tidak Aktif"
        keterangan = "-"
    return status, keterangan

def rekomendasi(kehadiran, tugas):
    if kehadiran == "Tinggi" and tugas == "Lengkap":
        return "Pertahankan prestasi!", "hijau"
    elif kehadiran == "Tinggi" and tugas == "Tidak Lengkap":
        return "Segera lengkapi tugas.", "kuning"
    elif kehadiran == "Rendah" and tugas == "Lengkap":
        return "Tingkatkan kehadiran!", "kuning"
    else:
        return "Konsultasi ke dosen.", "merah"

print()
cetak_judul("  SISTEM PRESENSI MAHASISWA  ")
print(warna("  Mata Kuliah : Kecerdasan Komputasional".ljust(LEBAR), "abu"))
garis("═", warna_kode="cyan")
print()

hasil_semua = []

for i, mhs in enumerate(data_mahasiswa, 1):
    nama, kehadiran, tugas = mhs
    status, keterangan = klasifikasi(kehadiran, tugas)
    saran, warna_saran = rekomendasi(kehadiran, tugas)
    hasil_semua.append(status)

    warna_status = "hijau" if status == "Aktif" else "merah"

    print(warna(f"  [{i}] {nama}", "putih", "bold"))
    garis("─")
    print(f"  {'Kehadiran':<14}: {warna(kehadiran, 'cyan')}")
    print(f"  {'Tugas':<14}: {warna(tugas, 'cyan')}")
    print(f"  {'Status':<14}: {warna(status, warna_status, 'bold')}")
    print(f"  {'Keterangan':<14}: {warna(keterangan, 'kuning')}")
    print(f"  {'Rekomendasi':<14}: {warna(saran, warna_saran)}")
    garis("─")
    print()

aktif        = hasil_semua.count("Aktif")
tidak_aktif  = hasil_semua.count("Tidak Aktif")
total        = len(hasil_semua)
persen_aktif = round((aktif / total) * 100)

print()
garis("═", warna_kode="cyan")
print(warna("  REKAP DATA".center(LEBAR), "cyan", "bold"))
garis("═", warna_kode="cyan")
print(f"  {'Total Mahasiswa':<30}: {warna(str(total), 'putih', 'bold')}")
print(f"  {'Jumlah Aktif':<30}: {warna(str(aktif), 'hijau', 'bold')}")
print(f"  {'Jumlah Tidak Aktif':<30}: {warna(str(tidak_aktif), 'merah', 'bold')}")
print(f"  {'Tingkat Keaktifan':<30}: {warna(str(persen_aktif) + '%', 'kuning', 'bold')}")
garis("═", warna_kode="cyan")
print()