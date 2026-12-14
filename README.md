# Laporan Praktikum 09 — Konstruksi Binary Tree Kustom & Algoritma Traversal (DFS & BFS)

## Identitas Mahasiswa
- **Nama:** []yohanes alfianus rajing
- **NIM:** [250403010045]
- **Kelas:** [kelas B]

## Hasil Eksekusi Program & Unittest
> *(Tempelkan tangkapan layar output `python praktikum_09.py` dan `python -m unittest test_praktikum_09.py -v` di sini)*

## Jawaban Pertanyaan Analisis

### 1. Kategori Binary Tree pada Tugas 1
Pohon dengan simpul `A` sebagai root, anak `B` (memiliki anak kiri `D` dan kanan `E`), serta anak `C` (memiliki anak kanan `F`, tanpa anak kiri) termasuk kategori **Binary Tree biasa (unclassified / bukan Full, Complete, Perfect, maupun Skewed)**, dengan alasan teknis berikut:
- **Bukan Full Binary Tree:** Simpul `C` hanya memiliki satu anak (`F`), padahal *Full Binary Tree* mensyaratkan setiap simpul non-daun memiliki tepat 0 atau 2 anak.
- **Bukan Complete Binary Tree:** Pada level ke-2 (kedalaman 2), simpul terisi dari kiri ke kanan adalah `D`, `E`, dan `F`, namun posisi anak kiri `C` kosong (tidak terisi rapat dari kiri sebelum pindah ke posisi berikutnya).
- **Bukan Perfect Binary Tree:** Tidak semua level terisi penuh secara simetris (level 2 hanya memiliki 3 dari maksimal 4 simpul) dan seluruh daun tidak berada pada kedalaman yang sama (`D` dan `E` berada di kedalaman 2, sedangkan `F` berada di kedalaman 2, namun struktur level tersebut tidak penuh).
- **Bukan Skewed Binary Tree:** Pohon bercabang ke kiri maupun ke kanan (`B` memiliki dua anak dan `C` memiliki anak kanan), bukan condong seluruhnya ke satu sisi saja.

### 2. Mengapa Kalkulasi Ukuran Folder / Penghapusan Direktori Wajib Menggunakan Post-Order (LRN)?
Penghitungan ukuran total folder dan penghapusan direktori wajib menggunakan **Post-Order Traversal (`Left -> Right -> Node`)** karena pemrosesan simpul induk (`Node`) membutuhkan hasil dari seluruh sub-pohon/anak-anaknya (`Left` dan `Right`) terlebih dahulu:
- **Kalkulasi ukuran folder:** Ukuran sebuah folder adalah jumlah ukuran seluruh berkas dan subfolder di dalamnya. Subtree kiri dan kanan harus dihitung tuntas terlebih dahulu sebelum dijumlahkan ke folder induknya.
- **Penghapusan direktori:** Menghapus folder induk sebelum isinya dapat menyebabkan *dangling reference* / *orphan nodes* atau melanggar aturan sistem berkas yang mensyaratkan direktori dikosongkan terlebih dahulu sebelum dihapus. Dengan Post-Order, berkas dan subfolder di bagian terdalam dihapus lebih dulu, baru kemudian folder induknya dihapus.
- **Mengapa bukan Pre-Order (`Node -> Left -> Right`)?** Pre-Order memproses simpul induk sebelum anaknya, sehingga ukuran anak belum terkumpul saat induk dikunjungi, dan pada operasi hapus, induk akan dicoba dihapus sebelum anak-anaknya dibersihkan.

### 3. Keunikan Rekonstruksi Binary Tree dari Pre-Order dan Post-Order Saja
**Tidak selalu unik** jika hanya memiliki urutan **Pre-Order** dan **Post-Order** tanpa **In-Order**, khususnya ketika terdapat simpul yang hanya memiliki **satu anak** (karena dari Pre-Order dan Post-Order saja kita tidak dapat membedakan apakah satu anak tersebut berada di **left child** atau **right child**).

#### Contoh Dua Pohon Berbeda dengan Pre-Order dan Post-Order yang Sama
Misalkan pohon dengan root `A` dan satu simpul anak `B`:

- **Pohon 1 (`B` sebagai `left` child dari `A`):**
  ```text
    A
   /
  B