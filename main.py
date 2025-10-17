
import getpass
import os


def hitung_biaya_parkir(waktu:int):
    "waktu harus dalam jam"
    if waktu <= 1:
        return 3000
    if waktu <= 3:
        return 5000
    return ((waktu - 3) * 2000) + 5000

def kartegori_umur(umur:int):
    "umur hanya menerima tahun"
    if umur > 1000:
        print("Hormat tetua")
    if umur < 5:
        return "Balita"
    if umur >=5 and umur <=12:
        return "Anak-anak"
    if umur >=13 and umur <= 17:
        return "Remaja"
    if umur >= 18 and umur <= 59:
        return "Dewasa"
    if umur >= 60:
        return "Lansia"
    
def login_admin(user_name,user_password):
    Username = "admin"
    Password = "12345"
    if Username != user_name:
        return "Username salah "
    if Password != user_password:
        return "Password Salah"
    return "Login berhasil"

def nilai_besar_kecil(data_nilai:list):
    nilai_terbesar = float("-inf")
    nilai_terkecil = float("inf")
    for nilai1 in data_nilai:
        if nilai1 > nilai_terbesar:
            nilai_terbesar = nilai1
        if nilai1 < nilai_terkecil:
            nilai_terkecil = nilai1
    return [nilai_terkecil,nilai_terbesar]


def tampilan():
    print("="*10,"PILIH PROGRAM YANG AKAN DIJALANKAN","="*10,"\n1. menghitung biaya parkir berdasarkan lama waktu.\n2. menentukan kartegori umur seseorang.\n3. login sederhana\n4. mencari nilai terbesar dan terkecil\n0. keluar\n\n")

def main():
    run = 1
    while run:
        os.system("clear")
        tampilan()
        choice = input("masukkan pilihan anda (0-4):\n")
        match choice:
            case "0":
                print("terimakasih sudah mampir")
                run = 0
                break
            case "1":
                waktu = int(input("masukkan lama waktu anda (dalam jam):\t"))
                print(hitung_biaya_parkir(waktu))
                
            case "2":
                umur = int(input("masukkan umur anda (dalam tahun):\t"))
                print(kartegori_umur(umur))
                
            case "3":
                name_usr = input("masukkan username:\t")
                pass_usr = getpass.getpass("masukkan password:\t")
                print(login_admin(name_usr,pass_usr))
                
            case "4":
                data = []
                for i in range(int(input("jumlah angka (banyak yang ingin di inputkan):\t"))):
                    data.append(int(input(f"nilai ke-{i+1}:\t")))
                min_max = nilai_besar_kecil(data)
                print(f"nilai terkecilnya adalah {min_max[0]}\nnilai terbersarnya adalah {min_max[-1]}")
                
            case _:
                print("angka tidak tersedia")
        input(f'{"="*10}PROGRAM SEDERHANA{"="*10}\r')
            



if __name__ == "__main__":
    main()
