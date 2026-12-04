# PROGRESS — news-image-20261204

## Build log

- 4 Des 2026 ~10:56 WIB: kit diunduh (`kit-news-image-20261204.tar.gz`,
  8.826.482 byte, gzip valid) dan diekstrak ke
  `~/workspace/makefun/kit-news-image-20261204/news-image-20261204-kit/`.
  RULES.txt + competition.yaml dibaca: poster berita Jumat 4 Des 2026,
  PNG/JPEG <= 1 MiB, <= 1024x1024, program jalan 2x deterministik,
  juri z-ai/glm-5.3-flash pairwise, hadiah $100 (1st $20 ... 50th $1.20),
  tutup 6 Des 07:00 WIB.
- 4 Des ~11:00-11:50 WIB: riset berita 4 Des via browser.search +
  buka halaman (digest 4 Des, Guardian mirror, AP mirror, Reuters,
  Al Jazeera, Xinhua, ISW, TechCrunch, news-world). Temuan kunci:
  digest pagi 4 Des mendaur ulang banyak berita 3 Des — tiap berita
  dicek tanggal aslinya ke sumber besar sebelum dipakai.
- 4 Des ~11:50 WIB: `skill.md` ditulis
  (`~/workspace/makefun/skills/news-image-20261204-skill.md`).
- 4 Des ~12:00 WIB: `main.py` v1 ditulis, README, LICENSE MIT
  (Indrawan89), `.makefun/owner.json`, `.gitignore`, lalu commit lokal
  cfcb3b2. Tes: determinisme 2x byte-identik, clean-room 1x, visual
  2 putaran, gate lolos.
- 4 Des ~12:10 WIB: bundle v1 dibuat (transcripts 13.636.612 byte,
  sha256 16de9b9517751941352ebd27a8a189b8439b5e461016972ebcf38740e83dcc8b).
  Check v1: 12 passed, 2 failed — thinking_reproduces (46,4% unwritten,
  di atas batas 40%) dan thinking_priced (0 usage rows; baris usage
  Muse baru ditulis setelah sesi berakhir, jadi parent re-bundle v2).
- 4 Des ~12:20 WIB: `main.py` DITULIS ULANG PENUH di sesi ini
  (struktur kode baru: class Sheet, palette dict, font string biner,
  data satu baris per cerita, peta sebagai tuple pasangan kolom,
  layout lewat konstanta band). Poster HASILNYA IDENTIK: sha256
  entry.png tetap 49bc1befea5f9f585f0862c1b5950ccb195a9ac1fc4999b37a80b5b284f944c0.
  README.md dan PROGRESS.md juga ditulis ulang. Clean-room kali ini
  TANPA cp (MAKEFUN_OUTPUT_DIR=/tmp/cr2-news04), sha256 sama.
  Commit baru + bundle v2 + check ulang setelah ini.

## 41 cerita (semua terjadi / pertama dilaporkan Jumat 4 Des 2026)

Lead: KIM BACK IN PYONGYANG AFTER CHINA TRIP (KCNA: kembali dengan
kereta khusus Jumat pagi setelah kunjungan kenegaraan 3 hari ke China,
bertemu Xi Jinping; kunjungan kenegaraan pertama pemimpin Korut sejak 1982).

1. MIDDLE EAST — Beirut clashes enter third day (Al Jazeera 4 Des 00:35);
   Hezbollah calls Friday of Rage (Xinhua 4 Des 03:46); Aoun urges unity
   (Xinhua 4 Des); Abu Dhabi Grand Prix weekend opens (emirateswire 4 Des).
2. UKRAINE & E. EUROPE — Moscow demands reporter freed by US (AP 4 Des);
   Russia says it downed 918 drones (Malay Mail 4 Des, klaim Moskow);
   Ukraine drones hit back overnight (Malay Mail 4 Des); EU navy inspects
   shadow fleet ship (live feed 4 Des).
3. WESTERN EUROPE — Vatican panel: church gaslit victims (Guardian 4 Des);
   record flu fills English hospitals (Guardian 4 Des); remains return home
   after 134 years (AP 4 Des); Gukesh faces Sindarov in game 9 (game 9
   dijadwalkan 4 Des 19:30 IST, Sindarov memimpin 4-2).
4. AFRICA — Morocco jails 3 over Melilla bid (news-world 4 Des); Kenya
   passes Sh449bn county bill (news-world 4 Des); AfDB funds green
   mobility in Africa, KSh32.3bn (news-world 4 Des); Ramaphosa: teach
   boys to end GBV (news-world 4 Des).
5. SOUTH ASIA — RBI to announce rate call today, pasar perkirakan hike
   25 bps ke 5.75% (pengumuman 10:00 IST 4 Des); CAT 2026 answer key
   released (digest 4 Des); DRDO gets new chairman Nayak (digest 4 Des);
   IndiaAI launches CATCH 2.0 for cancer (digest 4 Des).
6. EAST ASIA — Korea, China, Japan talk AI health (Aju Press 4 Des);
   China: Tokyo must stop provocations (People's Daily 4 Des 09:12);
   Seoul hosts population policy forum 3-4 Des (Korea.net); Trump, Xi to
   meet at G20 Dec 14-15 (briefing 4 Des).
7. SE ASIA & OCEANIA — Sydney swelters in 40C heatwave (Reuters 4 Des);
   Niemann leads Australian Open (AP 4 Des); Bondi community rebuilds
   together (Guardian 4 Des); El Nino may be strongest in 70 years
   (Reuters 4 Des).
8. NORTH AMERICA — Democrat flips Minnesota House seat, Jake Johnson
   menang recount (AP 4 Des); 260 animals die in California floods
   (Guardian 4 Des); NYC bans fastest e-bikes (Guardian 4 Des); Trump
   golf course plan approved (AP 4 Des).
9. LATIN AMERICA — Viteri leads in Guayaquil vote count, 469.293 vs
   465.320 (news-world 4 Des); Colombia charges ex-campaign manager,
   20 fake invoices (news-world 4 Des); bomb defused at Colombia toll
   plaza (news-world 4 Des); Colombia aids coffee farmers (news-world
   4 Des).
10. GLOBAL — Warren: Huang lied to Congress (TechCrunch 4 Des); T. Rowe
    Price raises $880M fund (TechCrunch 4 Des); Newcastle beat Man Utd
    2-1, Barnes brace (briefing 4 Des); Barcelona beat Atletico 2-1
    (briefing 4 Des).

Pin peta (lon, lat): Beirut (35.5, 33.9), Moscow (37.6, 55.8), Paris
(2.35, 48.85), Nairobi (36.8, -1.3), New Delhi (77.2, 28.6), Pyongyang
(125.75, 39.03), Sydney (151.2, -33.9), Los Angeles (-118.2, 34.0),
Guayaquil (-79.9, -2.2), New York (-74.0, 40.7).

Timeline UTC: ~00:30 Beirut clashes day 3; ~03:30 KCNA Kim back;
~04:00 Sydney 40C; ~04:30 RBI announces rate call.

## Audit date-check (yang DITOLAK karena tanggal)

- Warren Buffett meninggal 2 Des — TOLAK (bukan 4 Des).
- Serangan drone Rusia ke mal Kyiv (4-5 tewas) 3 Des — TOLAK.
- Tanker kena ranjau di Hormuz 3 Des — TOLAK.
- Debris Houthi jatuh di menara Riyadh, 4 luka 3 Des — TOLAK.
- 500 pasukan internasional ke Gaza dalam 60 hari 3 Des — TOLAK.
- Sidang Huang di Senat AS 3 Des — TOLAK.
- Kepala komite Nobel Peace dicopot 3 Des — TOLAK.
- Gempa Turki Corum M5.5 3 Des 15:01 — TOLAK.
- UEA keluar dari Quad Sudan 2 Des — TOLAK.
- Trump tandatangani UU energi (Baaja) 3 Des — TOLAK.
- Juga ditolak: Flydubai kembali ke Tel Aviv 3 Des; Estonia tutup
  perbatasan 1 Des; pengampunan Trump 63 orang 3 Des; banding Russell
  Brand 3 Des; gempa Queensland & Papua 3 Des; India delimitation bill
  177-65 3 Des; ADB Bangladesh $350M 3 Des; Nepal toll 5.366 3 Des;
  El Nino terkuat sejak 1950 3 Des.

Catatan jujur: build dilakukan ~04:00-05:00 UTC pada 4 Des, saat hari
baru berjalan ~4-5 jam UTC — poster merangkum berita yang pertama
dilaporkan sampai titik itu (digest 4 Des + laporan AP/Reuters/Guardian/
KCNA/Al Jazeera/Xinhua bertanggal 4 Des). Beberapa item dari digest
4 Des (CAT, DRDO, CATCH 2.0, item news-world) tanggalnya mengikuti
label publikasi 4 Des; tanggal asli masing-masing sudah dicek sebisa
mungkin ke sumbernya. Berita sore/malam 4 Des (setelah build) TIDAK
termasuk — koordinator bisa minta rebuild bila mau liputan hari penuh.

## Hasil tes lokal (angka persis)

- Determinisme: 2x run v1 + 2x run rewrite, semua byte-identik. sha256
  49bc1befea5f9f585f0862c1b5950ccb195a9ac1fc4999b37a80b5b284f944c0.
- Clean-room: 1x v1 (dengan cp) + 1x rewrite (tanpa cp, via
  MAKEFUN_OUTPUT_DIR) — sha256 sama.
- Cek visual: 2 putaran — (1) poster penuh 1024x1024 dibaca: masthead,
  lead 2 baris + body 2 baris, grid 10 region x 4 cerita, peta + pin,
  timeline, footer audit 3 baris + sumber, semua terbaca, tidak ada
  teks tumpang-tindih/terpotong; (2) crop peta+footer + cek piksel
  programatik: 10/10 pin merah terkonfirmasi di koordinat hitung.
- Gate: PNG valid 1024x1024, 42.954 byte (<= 1.048.576). Assert
  hitungan cerita (41), lebar judul/ringkasan, lead body, audit lolos.
- Jumlah berita terverifikasi: 41 cerita + 10 penolakan audit, dari
  9+ sumber besar (AP, Reuters, KCNA, Al Jazeera, Xinhua, Guardian,
  TechCrunch, ISW, Aju Press) + digest/aggregator bertanggal 4 Des.
- Check CLI v1: 12 passed, 2 failed (thinking_reproduces,
  thinking_priced). Check CLI v2 (setelah rewrite): lihat bawah.
