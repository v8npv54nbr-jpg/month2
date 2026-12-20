import sqlite3

#name = input('введите ваше имя: ')
#print(name)
def create_tables(connection):
    connection.execute('''
       CREATE TABLE IF NOT EXISTS students(
          id INTEGER PRIMARY KEY,
          name TEXT,
          age INTEGER,
          city TEXT
       )
    ''')


def add_student(connection, name, age, city):
    print(f'внутри add student {name}, {age}, {city}')
    # INSERT добавляет строки в таблицу; id не указыввает - SQLite сам назначает
    connection.execute('''
    INSERT INTO students (name, age, city) VALUES 
    ('Kamila', 17, 'Bishkek')
    ''')
    connection.execute('''
    INSERT INTO students (name, age, city) VALUES 
    ('Kamila', 17, 'Bishkek')
    ''')

    conn.commit()

def get_all_students(connection):
    to_return = connection.execute(
        'SELECT * FROM students'
    ).fetchall()
    return to_return

if __name__ == '__main__':
    # connect() открывает соединение connection() с базой данных;
    # если файла "database.db" ещё нет, SQLite создаст его - данные живут
    conn = sqlite3.connect('database.db')
     # для начала нужно создать таблицу
    create_tables(conn)


    # добавим данные
    add_student(conn, name='Kamila', age=17, city='Bishkek')
    add_student(conn, name='Lyla', age=25, city='Karakol')


    #
    result = get_all_students(conn)
    print(result)
    for row in result:
        print(row)