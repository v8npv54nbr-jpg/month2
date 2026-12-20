import sqlite3

def create_tables(connection):
    connection.execute('''
       CREATE TABLE IF NOT EXISTS books(
          id INTEGER PRIMARY KEY,
          name TEXT,
          author TEXT,
          publication_year INTEGER,
          genre TEXT,
          number_of_pages INTEGER,
          number_of_copies INTEGER
       )
    ''')

def add_book(connection, name, author, publication_year, genre, number_of_pages, number_of_copies):
    print(f'внутри add book {name}, {author}, {publication_year}, {genre}, {number_of_pages}, {number_of_copies}')
    connection.execute('''
    INSERT INTO books(name, author, publication_year, genre, number_of_pages, number_of_copies)
    VALUES (?, ?, ?, ?, ?, ?)
    ''',
    (name, author, publication_year, genre, number_of_pages, number_of_copies),
                       )
    connection.commit()

def get_all_books(connection):
    to_return = connection.execute(
        'SELECT * FROM books'
    ).fetchall()
    return to_return

if __name__ == '__main__':
    conn = sqlite3.connect('data_base.db')
    create_tables(conn)


    add_book(conn, 'Anna Karenina', 'Leo Tolstoy', 1878, 'Realist novel', 864, 70_000_000)
    add_book(conn, 'Crime and punishment', 'Fyodor Dostoevsky', 1866, 'Literary fiction', 544, 10_000_000)
    add_book(conn, 'Don Quixote', 'Miguel de Cervantes', 1605, 'Satire / Adventure', 1072, 500_000_000)
    add_book(conn, 'A Tale of Two Cities', 'Charles Dickens', 1859, 'Historical fiction', 448 , 200_000_000)
    add_book(conn, 'The Little Prince', 'Antoine de Saint-Exupéry', 1943, 'Fantasy / Novella', 96, 200_000_000)
    add_book(conn, 'The Lord of the Rings', 'J. R. R. Tolkien', 1954, 'High fantasy', 1178, 150_000_000)
    add_book(conn, 'The Alchemist', 'Paulo Coelho', 1988, 'Fantasy / Quest', 208, 150_000_000)
    add_book(conn, "Harry Potter and the Philosopher's Stone", 'J. K. Rowling', 1997, 'Fantasy', 223, 120_000_000)
    add_book(conn, 'And Then There Were None', 'Agatha Christie', 1939, 'Mystery / Thriller', 272, 100_000_000)
    add_book(conn, "Alice's Adventures in Wonderland", 'Lewis Carroll', 1865, 'Fantasy / Absurdist', 192, 100_000_000)


    result = get_all_books(conn)
    for row in result:
        print(row)

    conn.close()





