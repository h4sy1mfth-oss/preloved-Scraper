import sqlite3
import pandas as pd

def init_db():
    conn = sqlite3.connect("preloved_data.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produk (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            kategori TEXT,
            nama_produk TEXT UNIQUE,
            harga TEXT,
            lokasi TEXT,
            gambar_url TEXT
        )
    """)
    conn.commit()
    conn.close()

def simpan_data(data_list):
    conn = sqlite3.connect("preloved_data.db")
    cursor = conn.cursor()
    for item in data_list:
        cursor.execute("""
            INSERT OR IGNORE INTO produk (kategori, nama_produk, harga, lokasi, gambar_url)
            VALUES (?, ?, ?, ?, ?)
        """, (item["kategori"], item["nama"], item["harga"], item["lokasi"], item["gambar"]))
    conn.commit()
    conn.close()

def ambil_semua_data():
    conn = sqlite3.connect("preloved_data.db")
    df = pd.read_sql_query("SELECT * FROM produk", conn)
    conn.close()
    return df