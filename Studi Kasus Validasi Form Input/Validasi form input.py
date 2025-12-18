print("\n=== VALIDASI FORM PENDAFTARAN ===")

nama = input("Masukkan nama lengkap: ")
telepon = input("Masukkan nomor telepon: ")
email = input("Masukkan email: ")

valid = True

if not nama.replace(" ", "").isalpha():
    print("Error: Nama harus berisi huruf saja")
    valid = False

if not telepon.isdigit():
    print("Error: Nomor telepon harus berisi angka")
    valid = False

if "@" not in email or "." not in email:
    print("Error: Email tidak valid")
    valid = False

if valid:
    print("Data pendaftaran valid")
