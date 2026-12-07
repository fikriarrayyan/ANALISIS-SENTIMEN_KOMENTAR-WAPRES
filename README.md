# Analisis Sentimen Masyarakat terhadap Pengunduran Diri Wakil Presiden di Media Sosial

## Deskripsi Proyek

Proyek ini merupakan penelitian analisis sentimen terhadap komentar masyarakat di YouTube mengenai isu pengunduran diri Gibran Rakabuming Raka sebagai Wakil Presiden.

Penelitian ini menggunakan pendekatan Natural Language Processing (NLP) dengan metode **Bidirectional Long Short-Term Memory (BiLSTM)** untuk mengklasifikasikan komentar ke dalam tiga kategori sentimen, yaitu positif, negatif, dan netral.

Pengumpulan data dilakukan secara mandiri menggunakan teknik web scraping pada 10 video YouTube yang relevan dengan topik penelitian.

## Tujuan Penelitian

1. Mengumpulkan komentar masyarakat dari YouTube menggunakan teknik web scraping.
2. Melakukan preprocessing untuk membersihkan dan mempersiapkan data teks.
3. Mengklasifikasikan komentar ke dalam sentimen positif, negatif, dan netral.
4. Menerapkan metode BiLSTM untuk klasifikasi sentimen.
5. Mengevaluasi performa model menggunakan metrik evaluasi klasifikasi.

## Keterkaitan dengan Sustainable Development Goals (SDGs)

Penelitian ini memiliki keterkaitan dengan **SDGs 16: Peace, Justice and Strong Institutions (Perdamaian, Keadilan, dan Kelembagaan yang Tangguh)**, khususnya Target 16.7.

Target 16.7 mendorong pengambilan keputusan yang responsif, inklusif, partisipatif, dan representatif.

Melalui analisis sentimen komentar YouTube, penelitian ini berupaya memahami berbagai tanggapan dan ekspresi pendapat masyarakat terhadap isu kepemimpinan publik di ruang digital.

Penelitian ini mendukung pemahaman terhadap partisipasi publik melalui pemanfaatan teknologi NLP, meskipun tidak mengukur secara langsung pencapaian Target SDGs 16.7.

## Dataset

Dataset diperoleh melalui proses web scraping dari 10 video YouTube.

| Keterangan | Jumlah |
|---|---:|
| Komentar awal hasil scraping | 899 |
| Komentar duplikat yang dihapus | 5 |
| Dataset akhir | 894 |
| Data training | 715 |
| Data testing | 179 |

Dataset akhir digunakan untuk proses preprocessing, pelabelan, pelatihan, dan pengujian model.

## Metodologi

### 1. Web Scraping

Mengumpulkan komentar publik dari 10 video YouTube yang relevan dengan topik penelitian.

### 2. Preprocessing

Tahapan pengolahan teks meliputi:

- Case Folding: mengubah seluruh teks menjadi huruf kecil.
- Cleaning: menghapus URL, mention, hashtag, angka, dan simbol yang tidak diperlukan.
- Stopword Removal: menghapus kata-kata umum yang kurang memberikan informasi penting.
- Stemming: mengubah kata berimbuhan menjadi kata dasar menggunakan Sastrawi.

Kata negasi seperti "tidak", "bukan", "belum", "jangan", dan "tanpa" dipertahankan.

### 3. Pelabelan Sentimen

Pelabelan dilakukan secara otomatis menggunakan model pretrained:

`w11wo/indonesian-roberta-base-sentiment-classifier`

Hasil pelabelan berupa tiga kelas, yaitu positif, negatif, dan netral.

Label yang dihasilkan merupakan pseudo-label, bukan anotasi manual oleh manusia.

### 4. Pembagian Dataset

Dataset dibagi menggunakan stratified split dengan rasio 80% data training dan 20% data testing.

- Training: 715 komentar.
- Testing: 179 komentar.
- Data training terdiri dari 572 data fit dan 143 data validasi.

Panjang urutan input dibatasi maksimal 100 token.

### 5. Pemodelan BiLSTM

Model menggunakan arsitektur Bidirectional LSTM dengan konfigurasi utama:

- Embedding dimension: 64.
- Bidirectional LSTM: 32 unit pada setiap arah.
- Dropout: 0,4.
- Dense layer: 32 neuron dengan aktivasi ReLU.
- Dropout: 0,2.
- Output: Soft
