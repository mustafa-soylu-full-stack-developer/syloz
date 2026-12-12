# SylOz — Kriptografik Ozet & Imza Motoru

> SHA-256/512/BLAKE2b cryptographic hash and HMAC-SHA256 signature engine

[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://python.org)
[![SYL](https://img.shields.io/badge/language-SYL-cyan.svg)](https://github.com/mustafa-soylu-full-stack-developer/syl)
[![Live](https://img.shields.io/badge/live-GitHub%20Pages-green.svg)](https://mustafa-soylu-full-stack-developer.github.io/syloz/)

**[Canli Site / Live Site](https://mustafa-soylu-full-stack-developer.github.io/syloz/)** — [GitHub](https://github.com/mustafa-soylu-full-stack-developer/syloz) — [Issues](https://github.com/mustafa-soylu-full-stack-developer/syloz/issues)

---

## Turkce

SylOz, dosya ve veri butunlugu dogrulayan kriptografik ozet motorudur. SHA-256, SHA-512, BLAKE2b, SHA-3 destegi. HMAC-SHA256 ile mesaj imzalama. 64 KB blok okuma. Zamanlama-guvenli karsilastirma. Sifir harici bagimlilik.

### Ozellikler

- SHA-256, SHA-512, BLAKE2b, SHA-3/256, SHA-3/512
- HMAC-SHA256 mesaj imzalama
- 64 KB blok-blok okuma (buyuk dosya destegi)
- hmac.compare_digest ile zamanlama-guvenli karsilastirma
- Kriptografik rastgele anahtar uretimi
- Sifir harici bagimlilik

### Kurulum

```bash
git clone https://github.com/mustafa-soylu-full-stack-developer/syloz.git
cd syloz

# Kullanim:
from syloz import SylOzMotoru
oz = SylOzMotoru("sha256")
h = oz.ozet(b"merhaba dunya")
print(oz.dogrula(b"merhaba dunya", h))  # True
h2 = oz.dosya_ozet("belge.pdf")
print(oz.dosya_dogrula("belge.pdf", h2))  # True

# HMAC
key = SylOzMotoru.rastgele_anahtar(32)
sig = SylOzMotoru.hmac_imzala(key, b"mesaj")
print(SylOzMotoru.hmac_dogrula(key, b"mesaj", sig))  # True
```

---

## English

SylOz is a cryptographic hash engine for file and data integrity verification. SHA-256, SHA-512, BLAKE2b, SHA-3 support. HMAC-SHA256 message signing. 64 KB block reading. Timing-safe comparison. Zero external dependencies.

### Features

- SHA-256, SHA-512, BLAKE2b, SHA-3/256, SHA-3/512
- HMAC-SHA256 message signing
- 64 KB block-by-block reading (large file support)
- Timing-safe comparison via hmac.compare_digest
- Cryptographic random key generation
- Zero external dependencies

---

## SYL Ekosistemi

Bu proje SYL programlama dili ekosistemi ile geliştirilmiştir.

| Modül | Aciklama |
|-------|----------|
| [SYL](https://github.com/mustafa-soylu-full-stack-developer/syl) | Iki dilli programlama dili (TR/EN) |
| [SylSir v2](https://github.com/mustafa-soylu-full-stack-developer/sylsir) | RSA-4096 + AES-256-GCM sifreleme |
| [SylDamga v2](https://github.com/mustafa-soylu-full-stack-developer/syldamga) | QR kod, steganografi, Orhun |
| [SylAmbar](https://github.com/mustafa-soylu-full-stack-developer/sylambar) | JSON belge veritabani |
| [SylOz](https://github.com/mustafa-soylu-full-stack-developer/syloz) | SHA-256/512/BLAKE2b ozet motoru |
| [SylGor](https://github.com/mustafa-soylu-full-stack-developer/sylgor) | .syl → HTML5 donusturucu |

---

## PWA — Cihazina Yukle / Install on Device

| Platform | Steps |
|----------|-------|
| Android | Chrome → menu → Add to Home Screen |
| iPhone/iPad | Safari → Share → Add to Home Screen |
| Windows/Mac | Chrome/Edge → address bar icon → Install |

Internetsiz calisir · Reklam yok · Veri toplanmaz · MIT lisansi

---

## Katki / Contributing

- [Oneri Gonder / Suggest an improvement](https://github.com/mustafa-soylu-full-stack-developer/syloz/issues/new?template=suggestion.md)
- [Hata Bildir / Report a bug](https://github.com/mustafa-soylu-full-stack-developer/syloz/issues/new?template=bug_report.md)
- Pull Request: `main` branch'ine gonderin, CI gecmeli

---

## Iletisim / Contact

[![GitHub](https://img.shields.io/badge/GitHub-mustafa-soylu-full-stack-developer-black.svg?logo=github)](https://github.com/mustafa-soylu-full-stack-developer)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Mustafa%20SOYLU-0077B5.svg?logo=linkedin)](https://www.linkedin.com/in/mustafa-soylu-full-stack-developer/)
[![X](https://img.shields.io/badge/X-mustafasoylu-black.svg?logo=x)](https://x.com/mustafasoylu)

---

<sub>Mustafa SOYLU tarafindan insanlik adina ucretsiz gelistirilmistir. / Developed free of charge by Mustafa SOYLU for the benefit of everyone.</sub>
