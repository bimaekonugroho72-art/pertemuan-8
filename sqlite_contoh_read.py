import tkinter as tk
import sqlite3

# Fungsi untuk membuat tabel di SQLite jika belum ada
def create_table():
    conn = sqlite3.connect('nilai_siswa.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS nilai_siswa (
                    nama_siswa TEXT,
                    biologi INTEGER,
                    fisika INTEGER,
                    inggris INTEGER,
                    prediksi_fakultas TEXT
                )''')
    conn.commit()
    conn.close()

# Fungsi untuk submit data
def submit():
    try:
        nama = entry_nama.get()
        bio = int(entry_bio.get())
        fis = int(entry_fis.get())
        ing = int(entry_ing.get())
        
        # Kondisi prediksi: nilai tertinggi menentukan fakultas
        # Asumsi nilai berbeda untuk setiap pilihan (jika sama, tidak dapat diprediksi)
        if bio > fis and bio > ing:
            pred = "Kedokteran"
        elif fis > bio and fis > ing:
            pred = "Teknik"
        elif ing > bio and ing > fis:
            pred = "Bahasa"
        else:
            pred = "Tidak dapat diprediksi (nilai sama)"
        
        # Simpan ke database
        conn = sqlite3.connect('nilai_siswa.db')
        c = conn.cursor()
        c.execute("INSERT INTO nilai_siswa VALUES (?, ?, ?, ?, ?)", (nama, bio, fis, ing, pred))
        conn.commit()
        conn.close()
        
        # Tampilkan hasil prediksi
        label_result.config(text=f"Prediksi Fakultas: {pred}")
        
        # Kosongkan entry setelah submit
        entry_nama.delete(0, tk.END)
        entry_bio.delete(0, tk.END)
        entry_fis.delete(0, tk.END)
        entry_ing.delete(0, tk.END)
        
    except ValueError:
        label_result.config(text="Error: Pastikan semua nilai adalah angka!")

# Membuat GUI dengan Tkinter
root = tk.Tk()
root.title("Prediksi Fakultas Siswa")

# Label dan Entry untuk input
tk.Label(root, text="Nama Siswa:").grid(row=0, column=0, padx=10, pady=5)
entry_nama = tk.Entry(root)
entry_nama.grid(row=0, column=1, padx=10, pady=5)

tk.Label(root, text="Nilai Biologi:").grid(row=1, column=0, padx=10, pady=5)
entry_bio = tk.Entry(root)
entry_bio.grid(row=1, column=1, padx=10, pady=5)

tk.Label(root, text="Nilai Fisika:").grid(row=2, column=0, padx=10, pady=5)
entry_fis = tk.Entry(root)
entry_fis.grid(row=2, column=1, padx=10, pady=5)

tk.Label(root, text="Nilai Inggris:").grid(row=3, column=0, padx=10, pady=5)
entry_ing = tk.Entry(root)
entry_ing.grid(row=3, column=1, padx=10, pady=5)

# Button submit
button_submit = tk.Button(root, text="Submit Nilai", command=submit)
button_submit.grid(row=4, column=0, columnspan=2, pady=10)

# Label untuk menampilkan hasil
label_result = tk.Label(root, text="")
label_result.grid(row=5, column=0, columnspan=2, pady=5)

# Buat tabel jika belum ada
create_table()

# Jalankan aplikasi
root.mainloop()