import sqlite3

# Connect to database
conn = sqlite3.connect('flowers_store.db')
cursor = conn.cursor()

# Create Categories table
cursor.execute('''
CREATE TABLE IF NOT EXISTS Categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
)
''')

# Create Flowers table
cursor.execute('''
CREATE TABLE IF NOT EXISTS Flowers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category_id INTEGER,
    price REAL,
    stock INTEGER,
    description TEXT,
    FOREIGN KEY (category_id) REFERENCES Categories(id)
)
''')

# Insert mock data into Categories
categories = [
    ('Roses',),
    ('Tulips',),
    ('Lilies',),
    ('Sunflowers',)
]
cursor.executemany('INSERT INTO Categories (name) VALUES (?)', categories)

# Insert mock data into Flowers
flowers = [
    ('Red Rose', 1, 10.0, 50, 'Beautiful red rose'),
    ('Yellow Tulip', 2, 8.0, 30, 'Bright yellow tulip'),
    ('White Lily', 3, 12.0, 20, 'Elegant white lily'),
    ('Giant Sunflower', 4, 15.0, 10, 'Tall sunflower'),
    ('Pink Rose', 1, 11.0, 40, 'Soft pink rose')
]
cursor.executemany('INSERT INTO Flowers (name, category_id, price, stock, description) VALUES (?, ?, ?, ?, ?)', flowers)

# Commit and close
conn.commit()
conn.close()

print("Database created successfully!")