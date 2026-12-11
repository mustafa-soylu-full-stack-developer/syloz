# -*- coding: utf-8 -*-
"""SylOz temel testleri."""
import os
import tempfile
import unittest
from pathlib import Path

try:
    from syloz import SylOzMotoru, SylozError
    AVAILABLE = True
except ImportError:
    try:
        import sys
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))
        from syloz import SylOzMotoru, SylozError
        AVAILABLE = True
    except ImportError:
        AVAILABLE = False


@unittest.skipUnless(AVAILABLE, "syloz not found")
class TestSylOz(unittest.TestCase):
    def setUp(self):
        self.oz = SylOzMotoru("sha256")

    def test_ozet_bos(self):
        h = self.oz.ozet(b"")
        self.assertEqual(len(h), 64)

    def test_ozet_tekrarlanabilir(self):
        self.assertEqual(self.oz.ozet(b"merhaba"), self.oz.ozet(b"merhaba"))

    def test_farkli_veri_farkli_ozet(self):
        self.assertNotEqual(self.oz.ozet(b"a"), self.oz.ozet(b"b"))

    def test_dogrula_dogru(self):
        v = b"SylOz test verisi"
        self.assertTrue(self.oz.dogrula(v, self.oz.ozet(v)))

    def test_dogrula_yanlis(self):
        self.assertFalse(self.oz.dogrula(b"a", "0" * 64))

    def test_dosya_ozet(self):
        with tempfile.NamedTemporaryFile(delete=False) as f:
            f.write(b"test dosyasi")
            tmp = f.name
        try:
            h = self.oz.dosya_ozet(tmp)
            self.assertEqual(len(h), 64)
            self.assertTrue(self.oz.dosya_dogrula(tmp, h))
        finally:
            os.unlink(tmp)

    def test_hmac_roundtrip(self):
        key = SylOzMotoru.rastgele_anahtar(32)
        msg = b"imzalanacak mesaj"
        sig = SylOzMotoru.hmac_imzala(key, msg)
        self.assertTrue(SylOzMotoru.hmac_dogrula(key, msg, sig))

    def test_hmac_yanlis_anahtar(self):
        key1 = SylOzMotoru.rastgele_anahtar(32)
        key2 = SylOzMotoru.rastgele_anahtar(32)
        sig = SylOzMotoru.hmac_imzala(key1, b"veri")
        self.assertFalse(SylOzMotoru.hmac_dogrula(key2, b"veri", sig))

    def test_blake2b(self):
        oz = SylOzMotoru("blake2b")
        h = oz.ozet(b"blake2b test")
        self.assertIsInstance(h, str)

    def test_gecersiz_algoritma(self):
        with self.assertRaises(SylozError):
            SylOzMotoru("md5")

    def test_kisa_hmac_anahtar(self):
        with self.assertRaises(SylozError):
            SylOzMotoru.hmac_imzala(b"kisa", b"veri")


if __name__ == "__main__":
    unittest.main()
