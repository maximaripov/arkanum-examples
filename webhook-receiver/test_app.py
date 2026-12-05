"""Tests for the verify function. Needs fastapi installed because app.py imports it: pip install fastapi"""
import unittest

from app import verify

SECRET, T, BODY = "whsec_test", 1700000000, b'{"event":"insider_trades.new"}'
SIG = f"t={T},v1=fcd8a77ccafd3ef9bab3741d081bf39e0a2b3ee68b4afc5c0442d29d0515083a"


class VerifyTest(unittest.TestCase):
    def test_good(self):
        self.assertTrue(verify(SECRET, SIG, BODY, now=T + 10))

    def test_changed_body(self):
        self.assertFalse(verify(SECRET, SIG, BODY + b" ", now=T + 10))

    def test_wrong_secret(self):
        self.assertFalse(verify("other", SIG, BODY, now=T + 10))

    def test_old(self):
        self.assertFalse(verify(SECRET, SIG, BODY, now=T + 301))

    def test_malformed(self):
        self.assertFalse(verify(SECRET, None, BODY, now=T))
        self.assertFalse(verify(SECRET, "garbage", BODY, now=T))


if __name__ == "__main__":
    unittest.main()
