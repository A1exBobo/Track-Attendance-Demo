
import sqlite3


class DatabaseHandler:
    def __init__(self, path_to_db):
        self.conn = sqlite3.connect(path_to_db)

    def CreateTable(self):
        cursor = self.conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS GYMATTENDANCE (
                Data TEXT PRIMARY KEY
            );
        """)

        self.conn.commit()

    def InsertDate(self, date):
        cursor = self.conn.cursor()

        cursor.execute("""
            INSERT OR IGNORE INTO GYMATTENDANCE (Data)
            VALUES (?);
        """, (date,))

        self.conn.commit()

    def DeleteRow(self, date):
        cursor = self.conn.cursor()

        cursor.execute("""
            DELETE FROM GYMATTENDANCE
            WHERE Data = ?;
        """, (date,))

        self.conn.commit()

    def GetAllDates(self):
        cursor = self.conn.cursor()

        cursor.execute("""
            SELECT Data
            FROM GYMATTENDANCE
            ORDER BY Data;
        """)

        return cursor.fetchall()

    def GetAttendanceCount(self):
        cursor = self.conn.cursor()

        cursor.execute("""
            SELECT COUNT(*)
            FROM GYMATTENDANCE;
        """)

        return cursor.fetchone()[0]

    def GetMonthlyAttendance(self):
        cursor = self.conn.cursor()

        cursor.execute("""
            SELECT strftime('%Y-%m', Data) AS Month,
                   COUNT(*) AS Total
            FROM GYMATTENDANCE
            GROUP BY Month
            ORDER BY Month;
        """)

        return cursor.fetchall()

    def CloseDb(self):
        self.conn.close()
