import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from datetime import datetime
import collections

# --- BAGIAN 1: CLASS UTAMA (OOP) ---

class Produk:
    def __init__(self, id_produk, nama, harga, stok):
        # Modul Tipe Data: Integer, String
        self.id_produk = id_produk
        self.nama = nama
        self.harga = int(harga)
        self.stok = int(stok)

    def kurangi_stok(self, jumlah):
        # Modul Pengkondisian & Function
        if self.stok >= jumlah:
            self.stok -= jumlah
            return True
        return False

class Transaksi:
    def __init__(self, produk, jumlah):
        self.produk = produk
        self.jumlah = int(jumlah)
        self.total_harga = self.produk.harga * self.jumlah
        self.waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def info(self):
        return f"[{self.waktu}] {self.produk.nama} x{self.jumlah} = Rp{self.total_harga}"

class TokoManajemen:
    def __init__(self):
        self.daftar_produk = {} # Dictionary untuk menyimpan produk
        self.antrian_transaksi = collections.deque() # Queue (Antrian)
        self.riwayat_stok = [] # Stack (Tumpukan - LIFO)
        self.transaksi_selesai = []

    def tambah_produk_baru(self, id_produk, nama, harga, stok):
        # Validasi ID
        if id_produk in self.daftar_produk:
            return False, "ID Produk sudah ada!"
        
        produk_baru = Produk(id_produk, nama, harga, stok)
        self.daftar_produk[id_produk] = produk_baru
        
        # Masukkan ke Stack Riwayat (Push)
        log = f"Stok Awal: {nama} (ID: {id_produk}) bertambah {stok}"
        self.riwayat_stok.append(log) 
        return True, "Produk berhasil ditambahkan."

    def tambah_ke_antrian(self, id_produk, jumlah):
        # Modul Pengkondisian
        if id_produk not in self.daftar_produk:
            return False, "ID Produk tidak ditemukan!"
        
        produk = self.daftar_produk[id_produk]
        if produk.stok < jumlah:
            return False, f"Stok tidak cukup! Sisa: {produk.stok}"

        # Membuat objek transaksi sementara dan masuk ke Queue
        transaksi_baru = Transaksi(produk, jumlah)
        self.antrian_transaksi.append(transaksi_baru)
        return True, "Transaksi masuk antrian."

    def proses_antrian_terdepan(self):
        # Modul Pengkondisian
        if not self.antrian_transaksi:
            return False, "Antrian kosong!"

        # Konsep Queue: Ambil yang paling depan (FIFO)
        transaksi = self.antrian_transaksi.popleft()
        
        # Eksekusi pengurangan stok
        sukses = transaksi.produk.kurangi_stok(transaksi.jumlah)
        
        if sukses:
            self.transaksi_selesai.append(transaksi)
            # Konsep Stack: Riwayat terbaru masuk paling atas (Push)
            log = f"PENJUALAN: {transaksi.produk.nama} terjual {transaksi.jumlah}. Sisa stok: {transaksi.produk.stok}"
            self.riwayat_stok.append(log)
            return True, f"Sukses memproses: {transaksi.produk.nama}"
        else:
            return False, "Gagal memproses (Stok berubah saat antri)."

# --- BAGIAN 2: GUI DENGAN TKINTER ---

class AplikasiToko:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Manajemen Toko Kelompok 32")
        self.root.geometry("900x600")
        
        self.toko = TokoManajemen()
        
        self.buat_ui()

    def buat_ui(self):
        # Frame Input Produk (Kiri Atas)
        frame_produk = tk.LabelFrame(self.root, text="Input Produk Baru", padx=10, pady=10)
        frame_produk.place(x=10, y=10, width=300, height=250)

        tk.Label(frame_produk, text="ID Produk:").pack(anchor="w")
        self.entry_id = tk.Entry(frame_produk)
        self.entry_id.pack(fill="x")

        tk.Label(frame_produk, text="Nama Produk:").pack(anchor="w")
        self.entry_nama = tk.Entry(frame_produk)
        self.entry_nama.pack(fill="x")

        tk.Label(frame_produk, text="Harga:").pack(anchor="w")
        self.entry_harga = tk.Entry(frame_produk)
        self.entry_harga.pack(fill="x")

        tk.Label(frame_produk, text="Stok Awal:").pack(anchor="w")
        self.entry_stok = tk.Entry(frame_produk)
        self.entry_stok.pack(fill="x")

        tk.Button(frame_produk, text="Tambah Produk", command=self.aksi_tambah_produk, bg="#4CAF50", fg="white").pack(pady=10, fill="x")

        # Frame Transaksi (Kiri Bawah)
        frame_transaksi = tk.LabelFrame(self.root, text="Buat Transaksi", padx=10, pady=10)
        frame_transaksi.place(x=10, y=270, width=300, height=200)

        tk.Label(frame_transaksi, text="ID Produk:").pack(anchor="w")
        self.entry_trans_id = tk.Entry(frame_transaksi)
        self.entry_trans_id.pack(fill="x")

        tk.Label(frame_transaksi, text="Jumlah Beli:").pack(anchor="w")
        self.entry_trans_jml = tk.Entry(frame_transaksi)
        self.entry_trans_jml.pack(fill="x")

        tk.Button(frame_transaksi, text="Masuk Antrian (Queue)", command=self.aksi_masuk_antrian, bg="#2196F3", fg="white").pack(pady=5, fill="x")
        tk.Button(frame_transaksi, text="Proses Antrian Terdepan", command=self.aksi_proses_antrian, bg="#FF9800", fg="white").pack(pady=5, fill="x")

        # Frame Display (Kanan)
        frame_display = tk.Frame(self.root)
        frame_display.place(x=320, y=10, width=560, height=580)

        # Tabel Produk
        tk.Label(frame_display, text="Daftar Produk:", font=("Arial", 10, "bold")).pack(anchor="w")
        self.text_produk = scrolledtext.ScrolledText(frame_display, height=8)
        self.text_produk.pack(fill="x", pady=(0, 10))

        # Tabel Antrian
        tk.Label(frame_display, text="Antrian Transaksi (Queue):", font=("Arial", 10, "bold")).pack(anchor="w")
        self.text_antrian = scrolledtext.ScrolledText(frame_display, height=8)
        self.text_antrian.pack(fill="x", pady=(0, 10))

        # Riwayat Stok (Stack)
        tk.Label(frame_display, text="Riwayat Stok (Stack - Terbaru diatas):", font=("Arial", 10, "bold")).pack(anchor="w")
        self.text_stack = scrolledtext.ScrolledText(frame_display, height=10)
        self.text_stack.pack(fill="both", expand=True)

    # --- FUNCTION / METHODS UNTUK INTERAKSI ---
    
    def update_tampilan(self):
        # Modul Perulangan (Looping) untuk menampilkan data
        
        # 1. Update List Produk
        self.text_produk.delete(1.0, tk.END)
        if not self.toko.daftar_produk:
            self.text_produk.insert(tk.END, "Belum ada produk.\n")
        else:
            for p in self.toko.daftar_produk.values():
                self.text_produk.insert(tk.END, f"ID: {p.id_produk} | {p.nama} | Rp{p.harga} | Stok: {p.stok}\n")

        # 2. Update Antrian (Queue)
        self.text_antrian.delete(1.0, tk.END)
        if not self.toko.antrian_transaksi:
            self.text_antrian.insert(tk.END, "Antrian Kosong.\n")
        else:
            for idx, t in enumerate(self.toko.antrian_transaksi):
                self.text_antrian.insert(tk.END, f"{idx+1}. Beli {t.produk.nama} (x{t.jumlah}) - Rp{t.total_harga}\n")

        # 3. Update Riwayat Stok (Stack)
        self.text_stack.delete(1.0, tk.END)
        # Menampilkan stack dari yang paling terakhir dimasukkan (LIFO)
        if not self.toko.riwayat_stok:
            self.text_stack.insert(tk.END, "Riwayat Kosong.\n")
        else:
            # Perulangan reversed untuk simulasi visual Stack
            for log in reversed(self.toko.riwayat_stok):
                self.text_stack.insert(tk.END, f"> {log}\n")

    def aksi_tambah_produk(self):
        try:
            id_p = self.entry_id.get()
            nama = self.entry_nama.get()
            harga = int(self.entry_harga.get())
            stok = int(self.entry_stok.get())

            if not id_p or not nama:
                messagebox.showerror("Error", "ID dan Nama tidak boleh kosong")
                return

            sukses, pesan = self.toko.tambah_produk_baru(id_p, nama, harga, stok)
            if sukses:
                messagebox.showinfo("Sukses", pesan)
                self.clear_entries([self.entry_id, self.entry_nama, self.entry_harga, self.entry_stok])
                self.update_tampilan()
            else:
                messagebox.showerror("Error", pesan)
        except ValueError:
            messagebox.showerror("Error", "Harga dan Stok harus angka!")

    def aksi_masuk_antrian(self):
        try:
            id_p = self.entry_trans_id.get()
            jml = int(self.entry_trans_jml.get())

            sukses, pesan = self.toko.tambah_ke_antrian(id_p, jml)
            if sukses:
                self.update_tampilan()
            else:
                messagebox.showerror("Gagal", pesan)
        except ValueError:
            messagebox.showerror("Error", "Jumlah harus angka!")

    def aksi_proses_antrian(self):
        sukses, pesan = self.toko.proses_antrian_terdepan()
        if sukses:
            messagebox.showinfo("Info", pesan)
        else:
            messagebox.showwarning("Peringatan", pesan)
        self.update_tampilan()

    def clear_entries(self, entries):
        for entry in entries:
            entry.delete(0, tk.END)

# --- MENJALANKAN PROGRAM ---
if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiToko(root)
    root.mainloop()