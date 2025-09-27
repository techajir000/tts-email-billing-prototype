import sqlite3
conn = sqlite3.connect('data/billable_ledger.sqlite')
for row in conn.execute("SELECT * FROM entries"):
    print(row)
conn.close()
