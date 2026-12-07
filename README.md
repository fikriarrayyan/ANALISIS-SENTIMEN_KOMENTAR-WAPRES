# ANALISIS-SENTIMEN_KOMENTAR-WAPRES
# Analisis Sentimen Komentar YouTube terhadap Isu Mundurnya Gibran Rakabuming Raka Menggunakan BiLSTM

## Deskripsi Proyek

Proyek ini merupakan penerapan Natural Language Processing (NLP) untuk menganalisis sentimen masyarakat terhadap isu mundurnya Gibran Rakabuming Raka melalui komentar pada platform YouTube.

Penelitian ini menggunakan metode **Bidirectional Long Short-Term Memory (BiLSTM)** untuk mengklasifikasikan komentar ke dalam tiga kategori sentimen, yaitu positif, negatif, dan netral.

Proyek ini mencakup proses pengumpulan data melalui web scraping, preprocessing teks, pelabelan sentimen otomatis, pelatihan model, evaluasi, serta implementasi model ke dalam aplikasi web berbasis Flask.

## Tujuan

- Mengumpulkan komentar masyarakat dari YouTube menggunakan teknik web scraping.
- Melakukan preprocessing untuk membersihkan dan mempersiapkan data teks.
- Mengklasifikasikan sentimen komentar ke dalam kategori positif, negatif, dan netral.
- Menerapkan model BiLSTM untuk klasifikasi sentimen.
- Mengimplementasikan model ke dalam aplikasi web untuk melakukan prediksi sentimen terhadap komentar baru.

## Dataset

Dataset diperoleh melalui proses scraping komentar dari 10 video YouTube yang berkaitan dengan topik penelitian.

| Keterangan | Jumlah |
|---|---:|
| Jumlah komentar sebelum penghapusan duplikat | 899 |
| Duplikat yang dihapus | 5 |
| Jumlah data akhir | 894 |
| Data latih | 715 |
| Data uji | 179 |

Pelabelan sentimen dilakukan secara otomatis menggunakan model pretrained `w11wo/indonesian-roberta-base-sentiment-classifier`. Dengan demikian, label yang digunakan merupakan pseudo-label hasil prediksi model tersebut.

## Metode Penelitian

Tahapan penelitian yang dilakukan:

1. **Web Scraping**  
   Mengumpulkan komentar YouTube yang berkaitan dengan topik penelitian.

2. **Preprocessing**  
   Membersihkan teks melalui case folding, penghapusan URL dan karakter yang tidak diperlukan, stopword removal, serta stemming menggunakan Sastrawi.

3. **Pelabelan Sentimen**  
   Memberikan label positif, negatif, dan netral secara otomatis menggunakan model pretrained Indo-RoBERTa.

4. **Tokenisasi dan Padding**  
   Mengubah teks menjadi urutan angka menggunakan tokenizer dan melakukan padding dengan panjang maksimum 100 token.

5. **Pembagian Dataset**  
   Membagi data menjadi 715 data latih dan 179 data uji.

6. **Pemodelan BiLSTM**  
   Melatih model Bidirectional Long Short-Term Memory untuk melakukan klasifikasi sentimen.

7. **Evaluasi Model**  
   Mengevaluasi performa model menggunakan accuracy, precision, recall, F1-score, dan confusion matrix.

8. **Implementasi Website**  
   Mengintegrasikan model ke aplikasi web berbasis Flask untuk melakukan prediksi sentimen terhadap komentar baru.

## Hasil Evaluasi

Model BiLSTM memperoleh hasil evaluasi sebagai berikut:

| Metrik | Hasil |
|---|---:|
| Accuracy | 58,10% |
| Weighted Precision | 68,12% |
| Weighted Recall | 58,10% |
| Weighted F1-Score | 60,61% |

Hasil tersebut menunjukkan bahwa model mampu melakukan klasifikasi sentimen, tetapi performanya masih memiliki keterbatasan, terutama dalam mengenali kelas netral dan positif.

## Teknologi yang Digunakan

- Python
- Google Colab
- Pandas dan NumPy
- TensorFlow dan Keras
- NLTK
- Sastrawi
- Indo-RoBERTa
- Flask
- HTML dan CSS
- GitHub

## Struktur Repository

File proyek disimpan pada direktori utama repository:

- `Colab_Gibran_BiLSTM_FINAL_FIKS.ipynb` — Notebook penelitian mulai dari pengolahan data hingga pengujian model.
- `app.py` — Program utama aplikasi web Flask.
- `model_bilstm.keras` — Model BiLSTM yang telah dilatih.
- `tokenizer.json` — Konfigurasi tokenizer.
- `config.json` — Konfigurasi model dan pemetaan label.
- `index.html` — Antarmuka aplikasi web.
- `style.css` — Tampilan dan desain aplikasi web.
- `requirements.txt` — Daftar dependensi Python.
- `run_windows.bat` — File untuk membantu menjalankan aplikasi pada Windows.

## Cara Menjalankan Website

1. Pastikan Python sudah terpasang.
2. Instal dependensi yang tercantum dalam `requirements.txt`.
3. Pastikan seluruh file model dan file pendukung tersedia pada lokasi yang sesuai dengan konfigurasi `app.py`.
4. Jalankan aplikasi menggunakan perintah:

   ```bash
   python app.py
   ```

5. Buka browser dan akses:

   ```text
   http://127.0.0.1:5000
   ```

## Keterbatasan Penelitian

- Data penelitian hanya berasal dari komentar pada 10 video YouTube.
- Pelabelan sentimen menggunakan model pretrained sehingga belum merupakan anotasi manual oleh manusia.
- Jumlah data relatif terbatas.
- Performa klasifikasi masih dapat ditingkatkan melalui pengembangan dataset dan metode pemodelan.

## Penutup

Proyek ini diharapkan dapat menjadi penerapan NLP dalam mengidentifikasi kecenderungan opini masyarakat melalui media sosial, khususnya komentar YouTube.

---

**Proyek Akademik — Natural Language Processing (NLP)**  
**Metode: Bidirectional Long Short-Term Memory (BiLSTM)**
