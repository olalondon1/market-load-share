from io import StringIO
from unittest import TestCase
from app import shares


def split(rows):
    return shares(StringIO("leg,fare_ngn,lot,kg\n" + rows))


class Manifest(TestCase):
    def test_late_pickup(self):
        with open("example.csv") as source:
            self.assertEqual(shares(source), {"A": 2111, "B": 4222, "C": 1667})

    def test_round_once(self):
        self.assertEqual(split("a,1,X,1\na,1,Y,1\nb,1,X,1\nb,1,Y,1"), {"X": 1, "Y": 1})

    def test_tie_uses_id(self):
        self.assertEqual(split("a,1,Y,1\na,1,X,1"), {"X": 1, "Y": 0})

    def test_fare_conservation(self):
        for fare in range(151):
            due = split("\n".join(f"a,{fare},{i},{i}" for i in range(1, 8)))
            self.assertEqual(sum(due.values()), fare)
            for lot, amount in due.items():
                self.assertLess(abs(28 * amount - fare * int(lot)), 28)

    def test_conflicting_fare(self):
        with self.assertRaisesRegex(ValueError, "conflicting"):
            split("a,2,X,2\na,3,Y,1")

    def test_invalid(self):
        for rows in ["", "a,2,X,0", "a,-1,Y,2", "a,1,X,1\na,1,X,2", "a,2,,1"]:
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                split(rows)
