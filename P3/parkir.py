jenis= input("jenis kendaraan (motor/mobil):")
jam= int(input("lama parkir(jam):"))
if jenis== "motor":
    tarif= 2000
elif jenis== "mobil":
    tarif= 5000
else:
    tarif=0
    print("jenis kendaraan tidak dikenal")
biaya= tarif*jam
if biaya >20000:
    biaya= 20000
print(f"biaya parkir:Rp{biaya:,}")
