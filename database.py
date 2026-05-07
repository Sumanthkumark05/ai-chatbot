import sqlite3

connection = sqlite3.connect('chatbot.db', check_same_thread=False)

cursor = connection.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS chats(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_message TEXT,
    bot_reply TEXT
)
''')

connection.commit()

def save_chat(user_message, bot_reply):

    cursor.execute('''
    INSERT INTO chats(user_message, bot_reply)
    VALUES (?, ?)
    ''', (user_message, bot_reply))

    connection.commit()