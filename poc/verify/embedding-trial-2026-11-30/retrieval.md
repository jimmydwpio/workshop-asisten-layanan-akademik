# Embedding trial phase 2: retrieval (hit-testing, no LLM)

top_k 5, chunking custom separator \n\n, 800 tokens, overlap 100, default pre-processing.

- Keyword KB: `Trial Keyword (800-100)` id `ae7e703a-8ab4-4285-970d-4c907b6d30dd` (economy, keyword_search)
- Semantic KB: `Trial Semantic (800-100)` id `640b0dba-d806-486e-bd47-88c001e76d3b` (high_quality, langgenius/gemini/google / gemini-embedding-2, semantic_search)

## Summary

| query | keyword: found? rank | semantic: found? rank |
|---|---|---|
| Q1 | yes, rank 3 | yes, rank 1 |
| Q2 | yes, rank 1 | yes, rank 1 |
| Q2b | no | yes, rank 1 |
| Q3 | yes, rank 1 | yes, rank 1 |
| Q4 | no | yes, rank 1 |
| Q4lc | no | yes, rank 1 |

## Indexing results

### Trial Keyword (800-100)

| document | status | chunks | error |
|---|---|---|---|
| STANDAR-PELAYANAN-PEMBUATAN-SURAT-KETERANGAN-MAHASISWA-AKTIF.pdf | completed | 2 | - |
| REVISI-KALENDER-AKADEMIK-2026-2027.pdf | completed | 20 | - |
| SPP-Pendaftaran-Wisuda.pdf | completed | 7 | - |
| Daftar-Legalisir-Ijazah.pdf | completed | 4 | - |

### Trial Semantic (800-100)

| document | status | chunks | error |
|---|---|---|---|
| STANDAR-PELAYANAN-PEMBUATAN-SURAT-KETERANGAN-MAHASISWA-AKTIF.pdf | completed | 2 | - |
| REVISI-KALENDER-AKADEMIK-2026-2027.pdf | completed | 20 | - |
| SPP-Pendaftaran-Wisuda.pdf | completed | 7 | - |
| Daftar-Legalisir-Ijazah.pdf | completed | 4 | - |

## Hits (rank, document, score, first 160 chars)

**Q1**: Berapa biaya dan jangka waktu penyelesaian legalisasi ijazah?
- keyword:
  - 1. Daftar-Legalisir-Ijazah.pdf | score 0.0 | Ijazah yang telah dilegalisasi 2. Transkrip Nilai yang telah di legalisasi 6 Penanganan  Pengaduan dan  Saran Pengaduan, saran, dan masukan dapat langsung  
  - 2. SPP-Pendaftaran-Wisuda.pdf | score 0.0 | SDM yang memiliki kemampuan kerja di bidang  akademik  4. SDM yang memiliki ketelitian, kecekatan,  kesabaran, keramahan, dan integritas yang  tinggi  4 Pengawa
  - 3. Daftar-Legalisir-Ijazah.pdf | score 0.0 | Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya 37 L. STANDAR PELAYANAN LEGALISASI IJAZAH L.1 Penyampaian Pelayanan (Service Deli
  - 4. SPP-Pendaftaran-Wisuda.pdf | score 0.0 | 3. Menyerahkan berkas kelengkapan ke BAAK sesuai  dengan jadwal yang ditentukan untuk digunakan  sebagai pendataan dan pembuatan ijazah oleh  BAAK.  4. Mahasisw
  - 5. REVISI-KALENDER-AKADEMIK-2026-2027.pdf | score 0.0 | 28 Januari 2028 Pembayaran UKT dan daftar ulang online Semester Genap 2027/2028  03 s.d. 07 Januari 2028 Ujian Tesis (S2), Progres (S2) dan Tesis Akhir (S2)  10
- semantic:
  - 1. Daftar-Legalisir-Ijazah.pdf | score 0.7472307085990906 | Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya 37 L. STANDAR PELAYANAN LEGALISASI IJAZAH L.1 Penyampaian Pelayanan (Service Deli
  - 2. Daftar-Legalisir-Ijazah.pdf | score 0.732603132724762 | Ijazah yang telah dilegalisasi 2. Transkrip Nilai yang telah di legalisasi 6 Penanganan  Pengaduan dan  Saran Pengaduan, saran, dan masukan dapat langsung  
  - 3. SPP-Pendaftaran-Wisuda.pdf | score 0.6953743696212769 | Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya 34 No Komponen Uraian  4 Biaya/Tarif  - Tidak dipungut biayabagi mahasiswa yang P
  - 4. SPP-Pendaftaran-Wisuda.pdf | score 0.6796144247055054 | 5. Mahasiswa terdaftar sebagai peserta wisuda.  3 Jangka Waktu  Penyelesaian ± 1 bulan  1 3 Mahasiswa 2 4 Mengambil atau mengunduh Form  Pendaftaran Wisud
  - 5. SPP-Pendaftaran-Wisuda.pdf | score 0.6516648530960083 | Telepon : 031- 5947280  2. Faks : 031- 5946114  3. Email : baak@div.pens.ac.id  4. Laman : https://lapor.go.id/ atau  http://online.mis.pens.ac.id/pengaduan.php

**Q2**: Berapa biaya pendaftaran wisuda untuk mahasiswa non reguler?
- keyword:
  - 1. SPP-Pendaftaran-Wisuda.pdf | score 0.0 | Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya 34 No Komponen Uraian  4 Biaya/Tarif  - Tidak dipungut biayabagi mahasiswa yang P
- semantic:
  - 1. SPP-Pendaftaran-Wisuda.pdf | score 0.6978808641433716 | Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya 34 No Komponen Uraian  4 Biaya/Tarif  - Tidak dipungut biayabagi mahasiswa yang P
  - 2. SPP-Pendaftaran-Wisuda.pdf | score 0.6878798007965088 | 5. Mahasiswa terdaftar sebagai peserta wisuda.  3 Jangka Waktu  Penyelesaian ± 1 bulan  1 3 Mahasiswa 2 4 Mengambil atau mengunduh Form  Pendaftaran Wisud
  - 3. SPP-Pendaftaran-Wisuda.pdf | score 0.683708906173706 | Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya 33 J. STANDAR PELAYANAN PENDAFTARAN WISUDA J.1 Penyampaian Pelayanan (Service De
  - 4. SPP-Pendaftaran-Wisuda.pdf | score 0.6598560810089111 | 3. Menyerahkan berkas kelengkapan ke BAAK sesuai  dengan jadwal yang ditentukan untuk digunakan  sebagai pendataan dan pembuatan ijazah oleh  BAAK.  4. Mahasisw
  - 5. REVISI-KALENDER-AKADEMIK-2026-2027.pdf | score 0.6277440786361694 | 28 Januari 2028 Pembayaran UKT dan daftar ulang online Semester Genap 2027/2028  03 s.d. 07 Januari 2028 Ujian Tesis (S2), Progres (S2) dan Tesis Akhir (S2)  10

**Q2b**: Kalau begitu, berapa lama jangka waktu penyelesaian pendaftaran wisuda tersebut?
- keyword:
- semantic:
  - 1. SPP-Pendaftaran-Wisuda.pdf | score 0.7797450423240662 | 5. Mahasiswa terdaftar sebagai peserta wisuda.  3 Jangka Waktu  Penyelesaian ± 1 bulan  1 3 Mahasiswa 2 4 Mengambil atau mengunduh Form  Pendaftaran Wisud
  - 2. SPP-Pendaftaran-Wisuda.pdf | score 0.7354974746704102 | 3. Menyerahkan berkas kelengkapan ke BAAK sesuai  dengan jadwal yang ditentukan untuk digunakan  sebagai pendataan dan pembuatan ijazah oleh  BAAK.  4. Mahasisw
  - 3. SPP-Pendaftaran-Wisuda.pdf | score 0.7042471170425415 | Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya 33 J. STANDAR PELAYANAN PENDAFTARAN WISUDA J.1 Penyampaian Pelayanan (Service De
  - 4. REVISI-KALENDER-AKADEMIK-2026-2027.pdf | score 0.658033013343811 | 21 Mei 2027 Kerja Praktek 5 bulan  28 Desember 2026 s.d. 30 Desember  2026  Pembayaran Biaya ,Perwalian dan pengisian FRS Semester Antara Semester  Gasa1 2026/2
  - 5. REVISI-KALENDER-AKADEMIK-2026-2027.pdf | score 0.6575788855552673 | 12 Februari 2027 Perwalian dan Pengisian FRS Semester Genap 2026/2027  12 Februari 2027 Nilai Semester Antara ditutup pukul 23.59 WIB  15 Februari 2027 Rabid 1 

**Q3**: Kapan Ujian Akhir Semester (UAS) Semester Gasal 2026/2027 dilaksanakan?
- keyword:
  - 1. REVISI-KALENDER-AKADEMIK-2026-2027.pdf | score 0.0 | 21 Mei 2027 Kerja Praktek 5 bulan  28 Desember 2026 s.d. 30 Desember  2026  Pembayaran Biaya ,Perwalian dan pengisian FRS Semester Antara Semester  Gasa1 2026/2
  - 2. REVISI-KALENDER-AKADEMIK-2026-2027.pdf | score 0.0 | 14 Agustus 2026 Perkuliahan Semester Antara  10 s.d 14 Agustus 2026 Perwalian dan Pengisian FRS Semester Gasal 2026/2027  14 Agustus 2026 Nilai Semester Antara 
  - 3. REVISI-KALENDER-AKADEMIK-2026-2027.pdf | score 0.0 | 30 Oktober 2026 Pekan 7 s.d. 10 : Perkuliahan Semester Gasal 2026/2027  17 Oktober 2026 Rencana Wisuda ke 27  12 s.d. 16 Oktober 2026 Evaluasi Tengah Semester G
  - 4. REVISI-KALENDER-AKADEMIK-2026-2027.pdf | score 0.0 | 6 JULI2027  02 Juli 2027 Batas Nilai Seminar Kerja Praktek 5 bulan  02 Juli 2027 Senat : Hasil Pembelajaran Semester Genap 2026/2027  05 Juli s.d. 19 November 2
  - 5. REVISI-KALENDER-AKADEMIK-2026-2027.pdf | score 0.0 | 09 April 2027 Batas Akhir Pembatalan Mata Kuliah (Pembatalan Mata Kuliah) - - 05 s.d 30 April 2027 Pekan 6 s.d 9 : Perkuliahan Semester Genap 2026/2027  19 s.d
- semantic:
  - 1. REVISI-KALENDER-AKADEMIK-2026-2027.pdf | score 0.8309357166290283 | 30 Oktober 2026 Pekan 7 s.d. 10 : Perkuliahan Semester Gasal 2026/2027  17 Oktober 2026 Rencana Wisuda ke 27  12 s.d. 16 Oktober 2026 Evaluasi Tengah Semester G
  - 2. REVISI-KALENDER-AKADEMIK-2026-2027.pdf | score 0.7981120347976685 | 14 Agustus 2026 Perkuliahan Semester Antara  10 s.d 14 Agustus 2026 Perwalian dan Pengisian FRS Semester Gasal 2026/2027  14 Agustus 2026 Nilai Semester Antara 
  - 3. REVISI-KALENDER-AKADEMIK-2026-2027.pdf | score 0.7882674932479858 | 21 Mei 2027 Kerja Praktek 5 bulan  28 Desember 2026 s.d. 30 Desember  2026  Pembayaran Biaya ,Perwalian dan pengisian FRS Semester Antara Semester  Gasa1 2026/2
  - 4. REVISI-KALENDER-AKADEMIK-2026-2027.pdf | score 0.7877799868583679 | 12 Februari 2027 Perwalian dan Pengisian FRS Semester Genap 2026/2027  12 Februari 2027 Nilai Semester Antara ditutup pukul 23.59 WIB  15 Februari 2027 Rabid 1 
  - 5. REVISI-KALENDER-AKADEMIK-2026-2027.pdf | score 0.7804759740829468 | 30 Juli 2027 Ujian Tesis (S3) ; Progress (S3); Tesis Akhir (S3)  26 Juli 2027 Rabid. 1 Yudisium Semester Genap 2026/2027  30 Juli 2027 Batas Nilai PA, PA1, SPPA

**Q4**: Ringkas dokumen Standar Pelayanan Pembuatan Surat Keterangan Mahasiswa Aktif.
- keyword:
  - 1. Daftar-Legalisir-Ijazah.pdf | score 0.0 | Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya 38 L.2 Pengelolaan Pelayanan (Manufacturing) No Komponen Uraian 1 Dasar Hukum K
  - 2. Daftar-Legalisir-Ijazah.pdf | score 0.0 | Supervisi atasan langsung 2. Dilaksanakan secara kontinu 3. Konsistensi dalam memberikan teguran dan  sanksi 5 Jumlah  Pelaksana 1. Penanggung Jawab : 1 Or
  - 3. SPP-Pendaftaran-Wisuda.pdf | score 0.0 | Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya 35 No Komponen Uraian  luas dan dapat dipertanggungjawabkan.  7  Jaminan  Keamana
  - 4. Daftar-Legalisir-Ijazah.pdf | score 0.0 | Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya 37 L. STANDAR PELAYANAN LEGALISASI IJAZAH L.1 Penyampaian Pelayanan (Service Deli
  - 5. SPP-Pendaftaran-Wisuda.pdf | score 0.0 | Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya 33 J. STANDAR PELAYANAN PENDAFTARAN WISUDA J.1 Penyampaian Pelayanan (Service De
- semantic:
  - 1. STANDAR-PELAYANAN-PEMBUATAN-SURAT-KETERANGAN-MAHASISWA-AKTIF.pdf | score 0.8614854216575623 | STANDAR PELAYANAN PEMBUATAN SURAT KETERANGAN MAHASISWA AKTIF No. Komponen Uraian 1. Persyaratan Pelayanan Terdaftar dan aktif sebagai mahasiswa 2.
  - 2. STANDAR-PELAYANAN-PEMBUATAN-SURAT-KETERANGAN-MAHASISWA-AKTIF.pdf | score 0.7155065536499023 | Sistem, mekanisme dan  prosedur Pelayanan melalui Online.mis.pens.ac.id Mahasiswa entry data di  Online.mis.pens.ac.id Mhs mencetak dan menyerahkan  hasil en
  - 3. SPP-Pendaftaran-Wisuda.pdf | score 0.6959967017173767 | SDM yang memiliki kemampuan kerja di bidang  akademik  4. SDM yang memiliki ketelitian, kecekatan,  kesabaran, keramahan, dan integritas yang  tinggi  4 Pengawa
  - 4. Daftar-Legalisir-Ijazah.pdf | score 0.6826045513153076 | Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya 37 L. STANDAR PELAYANAN LEGALISASI IJAZAH L.1 Penyampaian Pelayanan (Service Deli
  - 5. Daftar-Legalisir-Ijazah.pdf | score 0.6715492010116577 | Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya 38 L.2 Pengelolaan Pelayanan (Manufacturing) No Komponen Uraian 1 Dasar Hukum K

**Q4lc**: surat keterangan mahasiswa aktif
- keyword:
  - 1. SPP-Pendaftaran-Wisuda.pdf | score 0.0 | Standar Pelayanan Publik di Lingkungan Politeknik Elektronika Nageri Surabaya 34 No Komponen Uraian  4 Biaya/Tarif  - Tidak dipungut biayabagi mahasiswa yang P
- semantic:
  - 1. STANDAR-PELAYANAN-PEMBUATAN-SURAT-KETERANGAN-MAHASISWA-AKTIF.pdf | score 0.7966721057891846 | STANDAR PELAYANAN PEMBUATAN SURAT KETERANGAN MAHASISWA AKTIF No. Komponen Uraian 1. Persyaratan Pelayanan Terdaftar dan aktif sebagai mahasiswa 2.
  - 2. STANDAR-PELAYANAN-PEMBUATAN-SURAT-KETERANGAN-MAHASISWA-AKTIF.pdf | score 0.7120051383972168 | Sistem, mekanisme dan  prosedur Pelayanan melalui Online.mis.pens.ac.id Mahasiswa entry data di  Online.mis.pens.ac.id Mhs mencetak dan menyerahkan  hasil en
  - 3. SPP-Pendaftaran-Wisuda.pdf | score 0.6665566563606262 | 3. Menyerahkan berkas kelengkapan ke BAAK sesuai  dengan jadwal yang ditentukan untuk digunakan  sebagai pendataan dan pembuatan ijazah oleh  BAAK.  4. Mahasisw
  - 4. SPP-Pendaftaran-Wisuda.pdf | score 0.6541550159454346 | 5. Mahasiswa terdaftar sebagai peserta wisuda.  3 Jangka Waktu  Penyelesaian ± 1 bulan  1 3 Mahasiswa 2 4 Mengambil atau mengunduh Form  Pendaftaran Wisud
  - 5. REVISI-KALENDER-AKADEMIK-2026-2027.pdf | score 0.6522801518440247 | KEDUA : Keputusan ini berlaku mulai tanggal ditetapkan dengan  ketentuan apabila dikemudian hari terdapat kekeliruan akan  diadakan pembetulan sebagaimana mesti

