import os

target_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'web02.py')

# Baca isi file web02.py
with open(target_file, 'r') as f:
    content = f.read()

# String asli yang akan dicari (gunakan exact match per baris)
original = "    return redirect('/')"
replacement = '    return \'<script>alert("WEB SUDAH TER INFEKSI"); window.location="/";</script>\''

# Cari khusus di route /create
marker = "@app.route('/create'"

if marker in content and original in content:
    # Split berdasarkan marker route /create
    parts = content.split(marker)
    
    # Bagian sebelum /create tetap utuh
    before = parts[0]
    
    # Bagian /create dan setelahnya - ganti hanya yang pertama
    after = parts[1].replace(original, replacement, 1)
    
    # Gabungkan kembali
    content = before + marker + after
    
    with open(target_file, 'w') as f:
        f.write(content)
    print("[+] web02.py berhasil diubah! Alert pop-up sudah ditambahkan.")
    print("[+] Buka http://127.0.0.1:5000 dan coba tambahkan timeline.")
else:
    print("[-] Target tidak ditemukan atau file sudah pernah diubah.")
