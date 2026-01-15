import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
DB_NAME = "inventaris.db"

# --- Konfigurasi Database ---
def connect_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = connect_db()
    conn.execute("""
    CREATE TABLE IF NOT EXISTS barang (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nama_barang VARCHAR(100) NOT NULL,
        stok INTEGER NOT NULL,
        harga INTEGER NOT NULL
    )
    """)
    conn.commit()
    conn.close()

# --- Route Halaman Utama (Daftar Barang) ---
@app.route("/")
def index():
    conn = connect_db()
    items = conn.execute("SELECT * FROM barang").fetchall()
    conn.close()
    return render_template("index.html", items=items)

# --- Route Tambah Barang ---
@app.route("/add", methods=['GET', 'POST'])
def add():
    if request.method == "POST":
        nama = request.form["nama_barang"]
        stok = request.form["stok"]
        harga = request.form["harga"]
        
        conn = connect_db()
        conn.execute("INSERT INTO barang (nama_barang, stok, harga) VALUES (?, ?, ?)", (nama, stok, harga))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template("add.html")

# --- Route Edit Barang ---
@app.route("/edit/<int:id>", methods=['GET', 'POST'])
def edit(id):
    conn = connect_db()
    item = conn.execute("SELECT * FROM barang WHERE id = ?", (id,)).fetchone()
    
    if request.method == "POST":
        nama = request.form["nama_barang"]
        stok = request.form["stok"]
        harga = request.form["harga"]
        
        conn.execute("UPDATE barang SET nama_barang = ?, stok = ?, harga = ? WHERE id = ?", (nama, stok, harga, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    
    conn.close()
    return render_template("edit.html", item=item)

# --- Route Hapus Barang ---
@app.route("/delete/<int:id>")
def delete(id):
    conn = connect_db()
    conn.execute("DELETE FROM barang WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == "__main__":
    init_db()
    app.run(debug=True, port=5000)