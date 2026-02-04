catatan = []

def tambah_catatan():
    mapel = input("Masukkan mapel: ").strip()
    topik = input("Masukkan topik: ").strip()

    while True:
        durasi_input = input("Masukkan durasi belajar (menit): ").strip()
        try:
            durasi = int(durasi_input)
            if durasi <= 0:
                print("Durasi harus lebih dari 0 menit.")
                continue
            break
        except ValueError:
            print("Mohon masukkan angka untuk durasi (dalam menit).")

    catatan.append({
        "mapel": mapel,
        "topik": topik,
        "durasi": durasi
    })
    print("Catatan berhasil disimpan.")

def lihat_catatan():
    if not catatan:
        print("Belum ada catatan belajar.")
        return

    pilih = input("Ingin memfilter per mapel? (y/n): ").strip().lower()
    if pilih == 'y':
        nama_mapel = input("Masukkan nama mapel untuk difilter: ").strip()
        filtered = [c for c in catatan if c.get('mapel', '').lower() == nama_mapel.lower()]
        if not filtered:
            print(f"Tidak ada catatan untuk mapel '{nama_mapel}'.")
            return
        data = filtered
        print(f"\n=== Catatan untuk mapel: {nama_mapel} ===")
    else:
        data = catatan
        print("\n=== Daftar Catatan Belajar ===")

    for i, c in enumerate(data, start=1):
        print(f"{i}. Mapel : {c.get('mapel', '')}")
        print(f"   Topik : {c.get('topik', '')}")
        print(f"   Durasi : {c.get('durasi', 0)} menit")
        print("-----------------------------")

def total_waktu():
    if not catatan:
        print("Belum ada catatan belajar.")
        return

    total = sum(c.get("durasi", 0) for c in catatan)
    print(f"Total waktu belajar: {total} menit")

def menu():
    print("\n=== Study Log App ===")
    print("1. Tambah catatan belajar")
    print("2. Lihat catatan belajar")
    print("3. Total waktu belajar")
    print("4. Keluar")

while True:
    menu()
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_catatan()
    elif pilihan == "2":
        lihat_catatan()
    elif pilihan == "3":
        total_waktu()
    elif pilihan == "4":
        print("Terima kasih, terus semangat belajar!")
        break
    else:
        print("Pilihan tidak valid")
        