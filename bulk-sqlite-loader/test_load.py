import gzip
import sqlite3
import unittest

import load

CSV = b'ticker,value,note\nABC,100,"has, comma"\nXYZ,200,plain\n'


class LoadTest(unittest.TestCase):
    def test_load_csv_gz(self):
        db = sqlite3.connect(":memory:")
        self.assertEqual(load.load_csv_gz(gzip.compress(CSV), db), 2)
        self.assertEqual(db.execute("select ticker, note from trades order by ticker").fetchall(),
                         [("ABC", "has, comma"), ("XYZ", "plain")])
        self.assertEqual(db.execute("select sum(cast(value as integer)) from trades").fetchone()[0], 300)

    def test_second_year_appends(self):
        db = sqlite3.connect(":memory:")
        load.load_csv_gz(gzip.compress(CSV), db)
        load.load_csv_gz(gzip.compress(CSV), db)
        self.assertEqual(db.execute("select count(*) from trades").fetchone()[0], 4)


if __name__ == "__main__":
    unittest.main()
