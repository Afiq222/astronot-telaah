"""Cek sitasi bernomor [n] di badan naskah terhadap daftar pustaka. Tidak mengubah berkas.

Pakai (PDF butuh pymupdf: pip install pymupdf; teks/Markdown tidak butuh apa-apa):
  python cek_sitasi_daftar.py naskah.pdf [--judul-pustaka "DAFTAR PUSTAKA"]
Melaporkan:
  - dikutip tapi tidak ada di daftar pustaka (hilang)
  - ada di daftar pustaka tapi tidak pernah dikutip (yatim)
  - urutan kemunculan pertama tidak menaik (gaya IEEE: [1], [2], [3] ... sesuai urutan muncul)
Bentuk sitasi yang dikenali: [4]  [2, 5]  [3-5]  [3–5]  [40, pp. 277–280]  [40, hlm. 12]
Daftar pustaka dikenali dari baris yang diawali [n]. Bagian daftar dipisah di judul terakhir yang cocok.
"""
import argparse, re, sys

# Nomor (atau daftar/rentang nomor), lalu lokator bebas sesudah koma: "pp. 277–280", "Sec. 2.1", "hlm. 12".
POLA = re.compile(r'\[(\d+(?:\s*[,–-]\s*\d+)*)(?:\s*,\s*[^\]\d][^\]]{0,80})?\]')


def _angka(grup):
    """'2, 5' -> [2,5]; '3-5' / '3–5' -> [3,4,5] (rentang wajar saja)."""
    out = []
    for bagian in re.split(r'\s*,\s*', grup.strip()):
        m = re.fullmatch(r'(\d+)\s*[–-]\s*(\d+)', bagian)
        if m and 0 < int(m.group(2)) - int(m.group(1)) <= 50:
            out += range(int(m.group(1)), int(m.group(2)) + 1)
        elif m:
            out += [int(m.group(1)), int(m.group(2))]
        else:
            out.append(int(bagian))
    return out


def pisah(teks, judul='DAFTAR PUSTAKA'):
    i = teks.upper().rfind(judul.upper())
    return (teks[:i], teks[i:]) if i >= 0 else (teks, '')


def analisis(badan, daftar):
    muncul = []  # urutan kemunculan pertama
    badan = re.sub(r'\s+', ' ', badan)  # sitasi sering terpotong di akhir baris PDF
    for m in POLA.finditer(badan):
        for n in _angka(m.group(1)):
            if n not in muncul:
                muncul.append(n)
    dikutip = set(muncul)
    terdaftar = {int(n) for n in re.findall(r'^\s*\[(\d+)\]', daftar, re.M)}
    hilang = sorted(dikutip - terdaftar)
    yatim = sorted(terdaftar - dikutip)
    urutan_salah = None
    for pos, n in enumerate(muncul, 1):
        if n != pos:
            urutan_salah = (pos, n)
            break
    return {'dikutip': len(dikutip), 'terdaftar': len(terdaftar), 'hilang': hilang,
            'yatim': yatim, 'urutan_salah': urutan_salah}


def baca(path):
    if path.lower().endswith('.pdf'):
        import fitz
        return '\n'.join(p.get_text() for p in fitz.open(path))
    return open(path, encoding='utf-8').read()


def main():
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    ap = argparse.ArgumentParser()
    ap.add_argument('berkas')
    ap.add_argument('--judul-pustaka', default='DAFTAR PUSTAKA')
    a = ap.parse_args()
    badan, daftar = pisah(baca(a.berkas), a.judul_pustaka)
    if not daftar:
        print(f'PERINGATAN: judul "{a.judul_pustaka}" tidak ditemukan; seluruh teks dianggap badan.')
    r = analisis(badan, daftar)
    print(f"dikutip {r['dikutip']} nomor, terdaftar {r['terdaftar']} nomor")
    print('hilang (dikutip, tidak ada di daftar):', r['hilang'] or '-')
    print('yatim (ada di daftar, tidak dikutip):', r['yatim'] or '-')
    if r['urutan_salah']:
        pos, n = r['urutan_salah']
        print(f'urutan kemunculan pertama tidak menaik: kemunculan ke-{pos} adalah [{n}], seharusnya [{pos}]')
    else:
        print('urutan kemunculan pertama: menaik')
    sys.exit(1 if (r['hilang'] or r['yatim'] or r['urutan_salah']) else 0)


if __name__ == '__main__':
    if len(sys.argv) == 1:  # uji diri
        assert _angka('2, 5') == [2, 5] and _angka('3-5') == [3, 4, 5] and _angka('3–5') == [3, 4, 5]
        b, d = pisah('Deng dkk. [1] dan [2, 3] serta [4, pp. 277–280].\nDAFTAR PUSTAKA\n[1] A\n[2] B\n[3] C\n[5] E\n')
        r = analisis(b, d)
        assert r['hilang'] == [4] and r['yatim'] == [5] and r['urutan_salah'] is None, r
        b2, d2 = pisah('Awal [2] lalu [1].\nDAFTAR PUSTAKA\n[1] A\n[2] B\n')
        assert analisis(b2, d2)['urutan_salah'] == (1, 2)
        assert analisis('tanpa sitasi [x] dan 2024', '')['dikutip'] == 0
        # lokator bentuk lain dan sitasi terpotong di akhir baris
        r = analisis('a [1, NIST SP 800‑115 Sec. 5.2.1] b [2, \nSec. 2.1] c [3, Secs. 4.3, 5] d [4, hlm. 12]', '')
        assert r['dikutip'] == 4 and r['urutan_salah'] is None, r
        assert analisis('lihat [2, 3] dan [3, 2024 data]', '')['dikutip'] == 2  # "2024" bukan lokator
        print('uji diri ok')
    else:
        main()
