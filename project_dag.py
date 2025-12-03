from collections import defaultdict # Import defaultdict dari modul collections 
                                    # untuk membuat dictionary khusus yang auto-create key

# =============================
# FUNGSI DETEKSI SIKLUS (DFS)
# =============================
def has_cycle(graf): # Definisikan fungsi untuk deteksi siklus di graf (DFS)
    """Deteksi siklus di graf menggunakan DFS"""
    visited = set() # Buat set untuk menyimpan node yang sudah dikunjungi
    rec_stack = set() # Buat set untuk menyimpan node dalam recursion stack (untuk deteksi siklus)
    
    def dfs(node): # Definisikan fungsi DFS (Depth-First Search) untuk traversal graf
        visited.add(node) # Tandai node saat ini sebagai sudah dikunjungi
        rec_stack.add(node) # Masukkan node ke recursion stack
        for tetangga, _ in graf[node]: # Loop setiap tetangga (neighbor) dari node sekarang
            if tetangga not in visited: # Jika tetangga belum dikunjungi
                if dfs(tetangga): # Rekursi ke tetangga, jika ada siklus return True
                    return True
            elif tetangga in rec_stack: # Jika tetangga ada di recursion stack, berarti ada siklus balik
                return True
        rec_stack.remove(node) # Hapus node dari recursion stack setelah selesai (backtrack)
        return False
    
    for node in list(graf.keys()): # Loop setiap node di graf
        if node not in visited: # Jika node belum dikunjungi
            if dfs(node): # Jalankan DFS, jika ada siklus return True
                return True
    return False # Jika tidak ada siklus di semua node, return False


# =============================
# DAG SHORTEST PATH (TOPOLOGICAL)
# =============================
def topological_sort(node, visited, stack, graf): # Definisikan fungsi topological sort menggunakan DFS
    visited.add(node) # Tandai node saat ini sebagai sudah dikunjungi
    for tetangga, _ in graf[node]: # Loop setiap tetangga dari node
        if tetangga not in visited: # Jika tetangga belum dikunjungi
            topological_sort(tetangga, visited, stack, graf) # Rekursi topological sort ke tetangga
    stack.append(node) # Push node ke stack setelah semua tetangga diproses 


def dag_shortest_path(graf, start, end): # Definisikan fungsi hitung jalur terpendek di DAG
    visited = set() # Buat set untuk menyimpan node yang sudah dikunjungi
    stack = [] # Buat list untuk menyimpan urutan topologis node
    for node in list(graf.keys()): # Loop setiap node di graf
        if node not in visited: # Jika node belum dikunjungi
            topological_sort(node, visited, stack, graf) # Jalankan topological sort dari node ini
    stack.reverse() # Reverse stack untuk mendapatkan urutan topologis yang benar

    jarak = {node: float('inf') for node in graf} # Buat dictionary jarak dengan nilai infinity untuk semua node
    jarak[start] = 0 # Set jarak node start menjadi 0 (titik awal)
    jalur = {node: [] for node in graf} # Buat dictionary jalur untuk menyimpan path ke setiap node
    jalur[start] = [start] # Set jalur start dengan node start itu sendiri

    print("\n=== Log Proses Per Iterasi ===") # Print header untuk menampilkan log proses iterasi

    for node in stack: # Loop setiap node sesuai urutan topologis
        if jarak[node] != float('inf'): # Jika node bisa dicapai dari start
            print(f"\nMemproses node: {node} (jarak sementara = {jarak[node]} km)") # Print node yang sedang diproses dan jarak sementaranya
            for tetangga, bobot in graf[node]: # Loop setiap tetangga dari node saat ini beserta bobot edge-nya
                if jarak[tetangga] > jarak[node] + bobot: # Jika jalur baru lebih pendek dari jalur lama (relaxation)
                    jarak[tetangga] = jarak[node] + bobot # Update jarak tetangga dengan jalur terpendek baru
                    jalur[tetangga] = jalur[node] + [tetangga] # Update jalur tetangga dengan menambah node saat ini
                    print(f"  Update jarak ke {tetangga} = {jarak[tetangga]} km") # Print informasi update jarak
                else:
                    print(f"  {tetangga} tidak diperbarui (jarak lebih besar)") # Print informasi bahwa tetangga tidak diupdate

    return jarak, jalur # Return dictionary jarak dan jalur yang sudah dihitung


# =============================
# PROGRAM UTAMA
# =============================
print("======================================") # Print header program
print("  PROGRAM JALUR TERPENDEK ANTAR KOTA") # Print judul program
print("     (DAG Shortest Path Topological)")# Print keterangan metode yang digunakan
print("======================================") # Print garis pemisah

# --- Input jumlah kota dengan validasi ---
while True: # Loop terus sampai input valid
    try:
        n = int(input("\nMasukkan jumlah kota: ")) # Minta input jumlah kota dan convert ke integer
        if n < 2: # Jika jumlah kota kurang dari 2
            print("Jumlah kota minimal 2, coba lagi!") # Print pesan error
            continue # Lanjut ke iterasi loop berikutnya
        break # Keluar dari loop jika input valid
    except ValueError: # Jika input bukan angka
        print("Input tidak valid! Masukkan angka bulat (contoh: 5).") # Print pesan error

# --- Input nama kota ---
kota = [] # Buat list kosong untuk menyimpan nama-nama kota
for i in range(n): # Loop untuk memasukkan n nama kota
    nama = input(f"Masukkan nama kota ke-{i+1}: ").strip() # Minta input nama kota ke-i dan hapus whitespace di awal/akhir
    while not nama: # Loop jika nama kosong
        print("Nama kota tidak boleh kosong!") # Print pesan error
        nama = input(f"Masukkan nama kota ke-{i+1}: ").strip() # Minta input ulang nama kota
    kota.append(nama) # Tambahkan nama kota ke list

# --- Pastikan jumlah sesuai input awal ---
if len(kota) != n: # Jika jumlah kota yang diinput tidak sesuai
    print(f"\n❌ Jumlah nama kota tidak sesuai! Anda memasukkan {len(kota)}, seharusnya {n}.") # Print pesan error dengan detail
    exit() # Hentikan program

# --- Input jarak antar kota ---
graf = defaultdict(list) # Buat defaultdict untuk menyimpan graf (adjacency list)
print("\nMasukkan jarak antar kota (dalam km):") # Print instruksi input jarak
print("Jika tidak terhubung, masukkan 0.") # Print instruksi tambahan

for i in range(n): # Loop untuk setiap kota pertama
    for j in range(i + 1, n): # Loop untuk setiap kota kedua (hanya pasangan unik)
        while True: # Loop sampai input jarak valid
            try:
                jarak = int(input(f"Jarak dari {kota[i]} ke {kota[j]}: ")) # Minta input jarak antar kota dan convert ke integer
                if jarak < 0: # Jika jarak negatif
                    print("❌ Jarak tidak boleh negatif!") # Print pesan error
                    continue # Lanjut loop untuk input ulang
                break # Keluar dari loop jika input valid
            except ValueError: # Jika input bukan angka
                print("❌ Input harus berupa angka!") # Print pesan error

        if jarak > 0: # Jika jarak ada (lebih dari 0)
            graf[kota[i]].append((kota[j], jarak)) # Tambahkan edge dari kota[i] ke kota[j] dengan bobot jarak

# --- Input asal & tujuan dengan validasi ---
while True: # Loop sampai input kota asal valid
    start = input("\nMasukkan kota asal: ").strip() # Minta input kota asal
    if start not in kota: # Jika kota asal tidak ada di list
        print("❌ Kota asal tidak ditemukan dalam daftar! Coba lagi.") # Print pesan error
    else:
        break # Keluar dari loop jika valid

while True: # Loop sampai input kota tujuan valid
    end = input("Masukkan kota tujuan: ").strip() # Minta input kota tujuan
    if end not in kota: # Jika kota tujuan tidak ada di list
        print("❌ Kota tujuan tidak ditemukan dalam daftar! Coba lagi.") # Print pesan error
    else:
        break # Keluar dari loop jika valid

# --- Cek siklus sebelum dijalankan ---
if has_cycle(graf): # Jalankan fungsi deteksi siklus
    print("\n❌ Graf tidak valid! Ditemukan siklus (graf bukan DAG).") # Print pesan error jika ada siklus
    print("Pastikan arah rute tidak membentuk lingkaran atau jalur balik.") # Print saran perbaikan
    exit() # Hentikan program
else:
    print("\n✅ Graf valid! Tidak ada siklus, lanjut menghitung jalur terpendek...") # Print pesan sukses jika tidak ada siklus

# --- Jalankan algoritma ---
jarak, jalur = dag_shortest_path(graf, start, end) # Jalankan fungsi dag_shortest_path dan simpan hasil jarak dan jalur

# --- Hasil akhir ---
print("\n======================================") # Print garis pemisah
print("       HASIL AKHIR ALGORITMA DAG") # Print header hasil
print("======================================") # Print garis pemisah

print(f"Kota Asal   : {start}") # Print kota asal
print(f"Kota Tujuan : {end}") # Print kota tujuan

if jarak[end] != float('inf'): # Jika ada rute dari start ke end
    print("\nJalur Terpendek :", " → ".join(jalur[end])) # Print jalur terpendek dengan menggabungkan list jalur dengan separator " → "
    print(f"Total Jarak     : {jarak[end]} km") # Print total jarak terpendek
else:
    print("\nTidak ada rute yang menghubungkan kota asal ke tujuan.") # Print pesan jika tidak ada rute
print("======================================") # Print garis pemisah akhir
