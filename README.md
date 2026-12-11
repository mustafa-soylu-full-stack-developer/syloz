# 🔍 SylOz — Kriptografik Özet & İmza Motoru

[![License](https://img.shields.io/badge/license-MIT-green)](#{})
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](#{})

> **[🌐 Canlı Site](https://mustafa-soylu-full-stack-developer.github.io/syloz/)** · [GitHub](https://github.com/mustafa-soylu-full-stack-developer/syloz)

## Türkçe

SHA-256, SHA-512, BLAKE2b, SHA-3 ile dosya ve veri bütünlüğü doğrulayan kriptografik özet motoru.
HMAC-SHA256 ile mesaj imzalama ve doğrulama. SYL ekosisteminin bütünlük katmanı.

### Özellikler
- SHA-256, SHA-512, BLAKE2b, SHA-3/256, SHA-3/512 desteği
- Büyük dosyalar için blok-blok okuma (64 KB)
- HMAC-SHA256 mesaj imzalama
- Zamanlama-güvenli karşılaştırma (`hmac.compare_digest`)
- Kriptografik rastgele anahtar üretimi
- Sıfır harici bağımlılık

```python
from syloz import SylOzMotoru
oz = SylOzMotoru("sha256")
h = oz.dosya_ozet("dosya.pdf")
print(oz.dosya_dogrula("dosya.pdf", h))  # True
```

## English

Cryptographic hash and signature engine for file and data integrity verification.

### Quick Start
```bash
git clone https://github.com/mustafa-soylu-full-stack-developer/syloz.git
cd syloz
python -m unittest tests/test_syloz.py
```

---
[![GitHub](https://img.shields.io/badge/GitHub-mustafa-soylu-full-stack-developer-black?logo=github)](https://github.com/mustafa-soylu-full-stack-developer)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Mustafa%20SOYLU-0077B5?logo=linkedin)](https://www.linkedin.com/in/mustafa-soylu-full-stack-developer/)

<sub>Mustafa SOYLU tarafından insanlık adına ücretsiz geliştirilmiştir.</sub>
