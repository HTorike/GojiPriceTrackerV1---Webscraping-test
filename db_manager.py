import sqlite3

DATABASE_FILE = 'priceTracker.db'

def create_table ():
    conn = sqlite3.connect(DATABASE_FILE)
    c = conn.cursor()

    c.execute (
        '''CREATE TABLE IF NOT EXISTS tracks (
        url TEXT PRIMARY KEY,
        target_price REAL NOT NULL,
        email TEXT NOT NULL,
        last_price REAL
        )
    ''')

    conn.commit()
    conn.close()

def add_test_track (url, target_price, email):
    conn = sqlite3.connect(DATABASE_FILE)
    c = conn.cursor()

    try:
        c.execute (
            '''INSERT OR REPLACE INTO tracks (url, target_price, email, last_price)
             VALUES (?, ?, ?, ?) 
             ''', (url, target_price, email, None))
        conn.commit()
        print(f"Produto adivionado/atualizado para {url}")
    except sqlite3.Error as e:
        print (f"Erro ao adicionar produto {e}")
    finally: 
        conn.close()

create_table()

test_url = "https://www.pichau.com.br/placa-de-video-gigabyte-radeon-rx-7800-xt-gaming-oc-16gb-gddr6-256-bit-gv-r78xtgaming-oc-16gd-nac"
test_target = 4000.00
test_email = "patrick231102@gmail.com"

add_test_track(test_url, test_target, test_email)
