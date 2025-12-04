class Student:
    def __init__(self, name):
        self.name = name
        self.scores = []

    def add_score(self, score):
        if 0 <= score <= 100:
            self.scores.append(score)
            print(f"Nilai {score} berhasil ditambahkan untuk {self.name}")
        else:
            print("Nilai harus antara 0-100!")

    def average_score(self):
        if self.scores:
            return sum(self.scores) / len(self.scores)
        return 0

def add_student(students):
    name = input("Masukkan nama siswa: ")
    students.append(Student(name))
    print(f"Siswa {name} berhasil ditambahkan!")

def add_score_to_student(students):
    if not students:
        print("Belum ada siswa yang terdaftar!")
        return
    print("Daftar siswa:")
    for i, s in enumerate(students):
        print(f"{i+1}. {s.name}")
    idx = int(input("Pilih nomor siswa: ")) - 1
    if 0 <= idx < len(students):
        score = float(input("Masukkan nilai siswa: "))
        students[idx].add_score(score)
    else:
        print("Nomor siswa tidak valid!")

def show_average_scores(students):
    if not students:
        print("Belum ada siswa yang terdaftar!")
        return
    for s in students:
        avg = s.average_score()
        status = "Lulus" if avg >= 70 else "Remedial"
        print(f"{s.name}: Rata-rata {avg:.2f} ({status})")

def main():
    students = []

    while True:
        print("\n=== MENU MANAJEMEN NILAI SISWA ===")
        print("\n=== Developed by Kel. 52 Gacor ===")
        print("1. Tambah siswa")
        print("2. Tambah nilai siswa")
        print("3. Tampilkan rata-rata nilai semua siswa")
        print("4. Keluar")
        choice = input("Pilih menu: ")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            add_score_to_student(students)
        elif choice == "3":
            show_average_scores(students)
        elif choice == "4":
            print("Program dihentikan. Terima kasih!")
            break
        else:
            print("Pilihan tidak valid!")

if __name__ == "__main__":
    main()
