import sqlite3

komandosql = "DELETE FROM tbcarsweb WHERE id = ?"

def hapusberdasarid(id, database):
    try:
        with sqlite3.connect(database) as koneksi:
            kursor = koneksi.cursor()
            kursor.execute(komandosql, (id,))
            koneksi.commit()
            
            return kursor.rowcount
    except sqlite3.OperationalError as errortolol:
        print(errortolol)
        return -1

