# -*- coding: utf-8 -*-
"""
syloz.py — Kriptografik ozet ve imza motoru.
SHA-256, SHA-512, HMAC-SHA256, BLAKE2b ile dosya ve veri butunlugu dogrulama.
Versiyon   : 2.65
Gelistirici: Mustafa SOYLU
LinkedIn   : https://www.linkedin.com/in/mustafa-soylu-full-stack-developer/
X (Twitter): https://x.com/mustafasoylu
"""
import hashlib
import hmac
import os
import struct
from pathlib import Path
from typing import Union


class SylozError(Exception):
    """SylOz ozet ve imza hatalari icin."""


class SylOzMotoru:
    """Dosya ve veri butunlugu dogrulayan kriptografik ozet motoru."""

    DESTEKLENEN = ("sha256", "sha512", "blake2b", "sha3_256", "sha3_512")

    def __init__(self, algoritma: str = "sha256"):
        if algoritma not in self.DESTEKLENEN:
            raise SylozError(
                f"Desteklenmeyen algoritma: {algoritma!r}. "
                f"Desteklenenler: {self.DESTEKLENEN}"
            )
        self.algoritma = algoritma

    def ozet(self, veri: bytes) -> str:
        """Veri baytlarindan onaltilik (hex) ozet uretir."""
        if not isinstance(veri, (bytes, bytearray)):
            raise SylozError("veri bytes olmali")
        h = hashlib.new(self.algoritma, veri)
        return h.hexdigest()

    def dosya_ozet(self, yol: Union[str, Path]) -> str:
        """Dosya icerigininden blok blok ozet uretir (buyuk dosya destegi)."""
        path = Path(yol)
        if not path.is_file():
            raise SylozError(f"Dosya bulunamadi: {yol}")
        h = hashlib.new(self.algoritma)
        with open(path, "rb") as f:
            while True:
                blok = f.read(65536)  # 64 KB blok
                if not blok:
                    break
                h.update(blok)
        return h.hexdigest()

    def dogrula(self, veri: bytes, beklenen_ozet: str) -> bool:
        """Veri ozetini beklenen ile karsilastirir (zamanlama-guvenligi)."""
        gercek = self.ozet(veri)
        return hmac.compare_digest(gercek, beklenen_ozet.lower())

    def dosya_dogrula(self, yol: Union[str, Path], beklenen_ozet: str) -> bool:
        """Dosya ozetini beklenen ile karsilastirir."""
        gercek = self.dosya_ozet(yol)
        return hmac.compare_digest(gercek, beklenen_ozet.lower())

    @staticmethod
    def hmac_imzala(anahtar: bytes, mesaj: bytes) -> str:
        """HMAC-SHA256 ile mesaji imzalar."""
        if len(anahtar) < 16:
            raise SylozError("HMAC anahtari en az 16 byte olmali")
        return hmac.new(anahtar, mesaj, hashlib.sha256).hexdigest()

    @staticmethod
    def hmac_dogrula(anahtar: bytes, mesaj: bytes, imza: str) -> bool:
        """HMAC imzasini dogrular (zamanlama-guvenligi)."""
        beklenen = hmac.new(anahtar, mesaj, hashlib.sha256).hexdigest()
        return hmac.compare_digest(beklenen, imza.lower())

    @staticmethod
    def rastgele_anahtar(uzunluk: int = 32) -> bytes:
        """Kriptografik rastgele anahtar uretir."""
        if uzunluk < 16:
            raise SylozError("Anahtar uzunlugu en az 16 byte olmali")
        return os.urandom(uzunluk)

    def __repr__(self) -> str:
        return f"SylOzMotoru(algoritma={self.algoritma!r})"
