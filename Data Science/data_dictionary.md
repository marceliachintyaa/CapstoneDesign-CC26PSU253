# Data Dictionary - EduPath

Dokumen ini menjelaskan struktur dataset yang digunakan dalam proyek EduPath. Dataset berisi data profil siswa yang mencakup informasi identitas, karakteristik belajar, aspirasi karier, serta nilai akademik pada beberapa mata pelajaran. Dataset ini digunakan untuk proses Data Science, Exploratory Data Analysis (EDA), dan pengembangan model rekomendasi jurusan/karier.

## Dataset Overview

| Informasi | Keterangan |
|---|---|
| Nama Dataset | Studies Career Recommendation Dataset |
| Sumber | Kaggle |
| Jumlah Data | 2.000 baris |
| Jumlah Kolom | 17 kolom |
| Tujuan Penggunaan | Analisis profil akademik dan perilaku belajar siswa untuk rekomendasi jurusan/karier |

## Data Dictionary

| No | Nama Kolom | Tipe Data | Deskripsi |
|---|---|---|---|
| 1 | `id` | Integer | Nomor unik untuk setiap siswa dalam dataset. |
| 2 | `first_name` | Object/String | Nama depan siswa. Kolom ini bersifat identitas dan tidak digunakan sebagai fitur utama model. |
| 3 | `last_name` | Object/String | Nama belakang siswa. Kolom ini bersifat identitas dan tidak digunakan sebagai fitur utama model. |
| 4 | `email` | Object/String | Alamat email siswa. Kolom ini bersifat identitas dan tidak digunakan sebagai fitur utama model. |
| 5 | `gender` | Object/String | Jenis kelamin siswa, misalnya male atau female. |
| 6 | `part_time_job` | Boolean | Menunjukkan apakah siswa memiliki pekerjaan paruh waktu. Nilai `True` berarti memiliki part-time job, sedangkan `False` berarti tidak. |
| 7 | `absence_days` | Integer | Jumlah hari ketidakhadiran siswa. Kolom ini dapat digunakan untuk melihat kedisiplinan atau keterlibatan siswa dalam kegiatan belajar. |
| 8 | `extracurricular_activities` | Boolean | Menunjukkan apakah siswa mengikuti kegiatan ekstrakurikuler. Nilai `True` berarti mengikuti ekstrakurikuler, sedangkan `False` berarti tidak. |
| 9 | `weekly_self_study_hours` | Integer | Jumlah jam belajar mandiri siswa dalam satu minggu. Kolom ini merepresentasikan kebiasaan belajar siswa. |
| 10 | `career_aspiration` | Object/String | Aspirasi atau tujuan karier siswa. Kolom ini dapat digunakan sebagai target/label dalam model rekomendasi karier. |
| 11 | `math_score` | Integer | Nilai siswa pada mata pelajaran Matematika. |
| 12 | `history_score` | Integer | Nilai siswa pada mata pelajaran Sejarah. |
| 13 | `physics_score` | Integer | Nilai siswa pada mata pelajaran Fisika. |
| 14 | `chemistry_score` | Integer | Nilai siswa pada mata pelajaran Kimia. |
| 15 | `biology_score` | Integer | Nilai siswa pada mata pelajaran Biologi. |
| 16 | `english_score` | Integer | Nilai siswa pada mata pelajaran Bahasa Inggris. |
| 17 | `geography_score` | Integer | Nilai siswa pada mata pelajaran Geografi. |

## Feature Grouping

| Kelompok Fitur | Kolom |
|---|---|
| Identitas Siswa | `id`, `first_name`, `last_name`, `email` |
| Demografi | `gender` |
| Perilaku Belajar | `part_time_job`, `absence_days`, `extracurricular_activities`, `weekly_self_study_hours` |
| Nilai Akademik | `math_score`, `history_score`, `physics_score`, `chemistry_score`, `biology_score`, `english_score`, `geography_score` |
| Target/Label | `career_aspiration` |

## Notes

- Kolom `first_name`, `last_name`, dan `email` tidak digunakan sebagai fitur prediktif karena merupakan data identitas pribadi.
- Kolom `career_aspiration` digunakan sebagai label atau target untuk memprediksi aspirasi karier siswa.
- Kolom nilai akademik dan perilaku belajar digunakan sebagai fitur utama dalam analisis dan pemodelan.
- Kolom boolean seperti `part_time_job` dan `extracurricular_activities` perlu dikonversi menjadi nilai numerik jika digunakan dalam model machine learning.
- Kolom kategorikal seperti `gender` dan `career_aspiration` perlu melalui proses encoding sebelum digunakan dalam model.
