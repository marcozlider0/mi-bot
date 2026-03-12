import sqlite3

# CONEXION BASE DE DATOS
conn = sqlite3.connect("database.db", check_same_thread=False)
cursor = conn.cursor()

# =========================
# TABLA USUARIOS
# =========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY,
saldo INTEGER DEFAULT 0,
rango TEXT DEFAULT 'Cliente'
)
""")

# =========================
# TABLA KEYS (STOCK)
# =========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS keys(
id INTEGER PRIMARY KEY AUTOINCREMENT,
producto TEXT,
dias INTEGER,
key TEXT,
vendida INTEGER DEFAULT 0
)
""")

# =========================
# TABLA COMPRAS
# =========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS compras(
id INTEGER PRIMARY KEY AUTOINCREMENT,
user_id INTEGER,
producto TEXT,
dias INTEGER,
key TEXT,
fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# =========================
# TABLA RECARGAS
# =========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS recargas(
id INTEGER PRIMARY KEY AUTOINCREMENT,
user_id INTEGER,
monto INTEGER,
admin_id INTEGER,
fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()