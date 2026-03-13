"""
Nama File       : Code_set_3.py
Tujuan Perogram : 
               menghitung nilai rata rata dari data numerik yang tersimpan 

Fitur Utama :
1. Menghitung rata rata dari data numerik
2. menangani kondisi ketika data yang di berikan kosong . 


IDENTITAS PENULIS 
Nama     : Reza Aurelia Saputri
NPM      : 25782080
Prodi    : TRI 
Kelas    : 2C

TANGGAL PEMBARUAN TERAKHIR : 13 MARET 2026 



"""
def avg(data):
    """
    MENGHITUNG NILAI RATA RATA DARI SEKUMPULAN DATA NUMERIK 

    PARAMETER :
    ----------

    Data : list dari int dan float 


    RETRUN
    ------
     float
     

         nilai rata rata dari seluruh nilai seruruh data yang di berikan 

         contoh : pengunaan 
         -----------
         > avg(20,40,50)
         76.6




    """
    total = 0
    for d in data:
        total += d
    return total/len(data)


print(avg([20,40,50]))
