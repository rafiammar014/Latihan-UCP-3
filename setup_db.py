import sqlite3

# Nama database harus sama dengan yang ada di app.py
DB_NAME = "inventaris.db"

def reset_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # 1. Hapus tabel lama jika ada (agar data tidak dobel saat dijalankan ulang)
    cursor.execute("DROP TABLE IF EXISTS barang")

    # 2. Buat tabel baru
    # [cite_start]Struktur tabel ini sama dengan yang ada di app.py [cite: 273-276]
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS barang (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nama_barang VARCHAR(100) NOT NULL,
        stok INTEGER NOT NULL,
        harga INTEGER NOT NULL
    )
    """)

    # 3. Siapkan data contoh (Dummy Data)
    data_awal = [
        ('Laptop ASUS Vivobook', 10, 8500000),
        ('Mouse Logitech Wireless', 25, 150000),
        ('Monitor LG 24 Inch', 8, 2100000),
        ('Keyboard Mechanical', 15, 450000),
        ('Printer Epson L3210', 5, 2300000)
    ]

    # 4. Masukkan data ke database
    cursor.executemany("INSERT INTO barang (nama_barang, stok, harga) VALUES (?, ?, ?)", data_awal)
    
    conn.commit()
    print(f"Berhasil! Database '{DB_NAME}' telah dibuat dan diisi dengan {len(data_awal)} barang contoh.")
    conn.close()

if __name__ == "__main__":
    reset_database()