import sqlite3
import datetime

class DatabaseManager:
    PATHH = "school_voting_system.db"
    def __init__(self, db_name=PATHH):
        self.db_name = db_name
        self.init_db()

    def init_db(self):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            # Create candidates table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS candidates (
                    position TEXT,
                    name TEXT,
                    PRIMARY KEY (position, name)
                )
            ''')#primary key is to avoid duplicate name or he/she cant run 3 position
            # Create votes table with timestamp
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS votes (
                    voter_name TEXT PRIMARY KEY,
                    president TEXT,
                    vice_president TEXT,
                    secretary TEXT,
                    timestamp TEXT
                )
            ''')
            conn.commit()

    def add_candidate(self, position, name):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('INSERT INTO candidates (position, name) VALUES (?, ?)', (position, name))
            conn.commit()

    def delete_candidate(self, position, name):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM candidates WHERE position=? AND name=?', (position, name))
            conn.commit()

    def get_candidates(self):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT position, name FROM candidates')
            candidates = {} #create a dict so that this is i can return
            for position, name in cursor.fetchall():#get all in table
                if position not in candidates:
                    candidates[position] = []#create new list for president
                candidates[position].append(name)#append the candidates name
            return candidates#return candidates

    def save_vote(self, voter_name, president, vice_president, secretary):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            # Get current timestamp
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            cursor.execute('''
                INSERT INTO votes (voter_name, president, vice_president, secretary, timestamp)
                VALUES (?, ?, ?, ?, ?)
            ''', (voter_name, president, vice_president, secretary, timestamp))
            conn.commit()

    def get_all_votes(self):
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT voter_name, president, vice_president, secretary, timestamp FROM votes ORDER BY timestamp DESC')#ORDER MEANS SORTED THE TIMESTAMP THE NEWER IS ON TOP
            return cursor.fetchall()