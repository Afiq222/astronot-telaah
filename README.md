# astronot-telaah 🚀🧐

> 📦 Bagian dari kumpulan [**astronot**](https://github.com/Afiq222/astronot): kumpulan skill Claude Code buat pejuang skripsi, TA, dan tesis.

Skill [Claude Code](https://docs.claude.com/en/docs/claude-code) buat **nelaah naskah akademikmu kayak dosen penguji yang tegas tapi adil, dan nelaah masukan dosen**, supaya kamu tahu bagian mana yang wajib dibetulin sebelum dosen yang nemuin.

## Buat apa?

- Mau tahu naskahmu **siap dikumpulin atau belum**.
- Penasaran dosen bakal protes di bagian mana, dan pengen siap jawab.
- Dapat komentar dosen dan bingung: **bener nggak sih? harus diikutin semua?**
- Butuh balasan WA yang singkat dan sopan buat dosen yang nggak sempat buka berkas.

## Cara kerjanya

Ada dua mode.

### 📄 Telaah naskah

1. **Baca konteks** (berkas konteks proyek, catatan versi, telaah sebelumnya), lalu tanya bagian mana yang ditelaah dan seberapa dalam.
2. **Telaah per lapisan**: alur masalah → rumusan → metode → evaluasi → kesimpulan; konsistensi istilah dan angka; klaim dan sitasi; kejujuran rumusan (yang belum dikerjakan nggak ditulis seolah sudah); metode dan evaluasi; bahasa dan format.
3. **Tiap temuan dicatat lengkap**: lokasi, kutipan kalimatnya, masalahnya, akibatnya, **kalimat pengganti**, dan dampak ke jumlah halaman.
4. **Digolongkan**: 🔴 Wajib (salah fakta, kontradiksi, bisa bikin nggak lulus), 🟡 Saran, ⚪ Catatan.
5. **Dicek sendiri dulu** ke naskah sebelum dilaporin. Yang sudah dicek dipisah dari yang masih dugaan.
6. **Laporan**: putusan siap/belum, temuan bertingkat, bagian yang sudah kuat (jangan diubah), 3–5 pertanyaan sidang dengan arah jawaban, dan apa yang belum dicek.

`scripts/cek_sitasi_daftar.py` membantu bagian sitasi: nemuin rujukan yang **hilang** (dikutip tapi nggak ada di daftar), **yatim** (ada di daftar tapi nggak dikutip), dan urutan kemunculan yang nggak menaik (gaya IEEE). Bentuk sitasi yang dikenali: `[4]`, `[2, 5]`, `[3-5]`, `[40, pp. 277–280]`, `[7, Sec. 3.3]`, termasuk yang terpotong di akhir baris PDF.

### 💬 Telaah masukan dosen

1. Daftar tiap komentar apa adanya.
2. Cek tiap komentar ke naskah dan sumbernya, jangan langsung setuju atau nolak.
3. Penilaian: ✅ benar, ✏️ benar tapi perlu rumusan/tempat lain, 💬 perlu didiskusikan, ❌ keliru (dengan bukti).
4. Rencana perbaikan urut prioritas.
5. **Draf balasan WA**: teks biasa, pendek, sopan, tanpa format.

## Contoh ngobrol

- "Telaah proposalku (`proposal.pdf`), batas 50 halaman. Fokus ke Bab 3."
- "Ini komentar dosenku: …. Mana yang bener? Bikinin balasan WA-nya."
- "Cek sitasiku: ada rujukan yang hilang atau yatim nggak?"

## Isi repo

| Berkas | Isi |
|---|---|
| `SKILL.md` | Alur dua mode dan aturan main |
| `references/rubrik_telaah.md` | Pertanyaan dan tanda bahaya per bagian naskah |
| `references/kasus_tepi.md` | 18 jebakan yang sering lolos (angka, klaim, evaluasi, status) |
| `references/templat_laporan.md` | Templat laporan, telaah masukan, dan balasan WA |
| `scripts/cek_sitasi_daftar.py` | Cek sitasi bernomor vs daftar pustaka |

## Pasang

```
git clone https://github.com/Afiq222/astronot-telaah "$HOME/.claude/skills/astronot-telaah"
```

Skrip sitasi untuk berkas teks/Markdown nggak butuh apa-apa; untuk PDF butuh `pip install pymupdf`. Uji skrip: `python scripts/cek_sitasi_daftar.py` tanpa argumen.

## 🌍 Pakai di luar Claude Code

Format skill ini (`SKILL.md` + `references/` + `scripts/`) adalah format **Agent Skills**.

- **claude.ai / Claude Desktop:** unduh ZIP repo ini, lalu unggah lewat Settings → Capabilities → Skills (nama menu bisa beda tiap versi), terus unggah naskahmu di percakapan. ✅ Jalan penuh.
- **ChatGPT / Gemini:** bikin Custom GPT atau Gem, tempel isi `SKILL.md` (tanpa bagian `---` paling atas) ke instruksi, dan unggah `references/` sebagai berkas pengetahuan. Skrip tidak jalan otomatis, tapi telaahnya tetap bisa.
- **Alat coding lain:** cek dokumentasinya soal dukungan format `SKILL.md`.

## Batasan

- Skill ini **hanya membaca**; naskahmu nggak diubah. Perbaikan berupa saran.
- Telaah ini bukan pengganti dosen. Ini cara buat nemuin masalah lebih awal.
- Claude bisa keliru. Karena itu tiap temuan dicek dulu ke naskah, dan kamu tetap perlu baca sendiri sumber yang kamu kutip.
- Kalimat pengganti itu bahan; tulis ulang pakai gayamu.

---

## 🚀 Seri astronot

Semua skill ada di satu tempat: [**github.com/Afiq222/astronot**](https://github.com/Afiq222/astronot).

| Skill | Buat apa |
|---|---|
| [astronot-nulis](https://github.com/Afiq222/astronot-nulis) | Nulis dan revisi naskah per versi, ditelaah dua "penelaah" |
| [astronot-telaah](https://github.com/Afiq222/astronot-telaah) | Telaah naskah kayak dosen penguji dan telaah masukan dosen |
| [astronot-cekkutipan](https://github.com/Afiq222/astronot-cekkutipan) | Cek kutipan terhadap PDF sumber, stabilo buktinya |
| [astronot-nyaripaper](https://github.com/Afiq222/astronot-nyaripaper) | Nyari dan nyatet pencarian literatur secara sistematis |
| [astronot-bacapaper](https://github.com/Afiq222/astronot-bacapaper) | Catatan baca satu paper dengan nomor halaman |
| [astronot-bandingin](https://github.com/Afiq222/astronot-bandingin) | Tabel pembanding paper dan paragraf kebaruan yang aman |
| [astronot-padatkan](https://github.com/Afiq222/astronot-padatkan) | Mangkas naskah yang kelebihan halaman tanpa ngubah isi |
| [astronot-humanizer-id](https://github.com/Afiq222/astronot-humanizer-id) | Tulis ulang paragraf yang kerasa AI jadi natural |
| [astronot-protokol](https://github.com/Afiq222/astronot-protokol) | Protokol eksperimen: pembekuan aturan dan penandaan butir |
| [astronot-konteks](https://github.com/Afiq222/astronot-konteks) | Berkas konteks proyek biar sesi baru langsung nyambung |
| [astronot-rilis](https://github.com/Afiq222/astronot-rilis) | Terbitin skill/proyek ke GitHub dengan aman dan gampang ditemukan |
| [astronot-latiansidang](https://github.com/Afiq222/astronot-latiansidang) | Latian sidang bareng Claude sebagai dosen penguji |
| [astronot-beresinfolder](https://github.com/Afiq222/astronot-beresinfolder) | Beresin folder TA tanpa ngehapus apa pun |

## Lisensi

MIT. Bebas dipakai, diubah, dan dibagikan; lihat berkas `LICENSE`.
