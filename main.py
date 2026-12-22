import sqlite3
from pathlib import Path

folder = Path(__file__).resolve().parent
con = sqlite3.connect(folder / "app.db")

con.execute("""
CREATE TABLE IF NOT EXISTS gear (
    id INTEGER PRIMARY KEY,
    name TEXT,
    category TEXT,
    value INTEGER
)
""")

data = [
    ("Палатка Альпика 2", "Палатка", 2400),
    ("Палатка Ветер 3", "Палатка", 3100),
    ("Палатка Лёгкая UL", "Палатка", 850),
    ("Палатка Шторм 4", "Палатка", 4200),
    ("Палатка Бивак 1", "Палатка", 950),
    ("Спальник Тепло -5", "Спальник", 1200),
    ("Спальник Лето", "Спальник", 700),
    ("Рюкзак Поход 60", "Рюкзак", 1500),
    ("Рюкзак Город 20", "Рюкзак", 600),
    ("Рюкзак Трек 80", "Рюкзак", 2100),
]

count = con.execute("SELECT COUNT(*) FROM gear").fetchone()[0]
if count == 0:
    con.executemany(
        "INSERT INTO gear (name, category, value) VALUES (?, ?, ?)",
        data
    )
    con.commit()

print("Все записи:")
rows = con.execute("SELECT * FROM gear ORDER BY id").fetchall()
for row in rows:
    print(row)

print("Выбранная категория:")
chosen_category = "Палатка"
rows = con.execute(
    "SELECT * FROM gear WHERE category = ?",
    (chosen_category,)
).fetchall()
for row in rows:
    print(row)

print("Фильтр:")
limit = 1000
rows = con.execute(
    "SELECT * FROM gear WHERE value > ?",
    (limit,)
).fetchall()
for row in rows:
    print(row)

print("Сортировка:")
rows = con.execute(
    "SELECT * FROM gear ORDER BY value ASC, id ASC"
).fetchall()
for row in rows:
    print(row)

record_id = 3
new_value = 920
con.execute(
    "UPDATE gear SET value = ? WHERE id = ?",
    (new_value, record_id)
)
con.commit()
print("После изменения:")
print(con.execute(
    "SELECT * FROM gear WHERE id = ?",
    (record_id,)
).fetchone())

record_id = 9
con.execute(
    "DELETE FROM gear WHERE id = ?",
    (record_id,)
)
con.commit()
print("После удаления:")
rows = con.execute("SELECT * FROM gear ORDER BY id").fetchall()
for row in rows:
    print(row)

con.close()
