import sys
import os

from models.book import book, bookCollection
from models.member import memberdata, memberList
from services.transaction import transactionManager
from services.report import reportGen
from utils.helper import gen_id, fmt

def setup():
  bc = bookCollection()
  ml = memberList()

  b1 = book(gen_id("B", 1), "Pemrograman Python", "Budi Santoso", 2020)
  b2 = book(gen_id("B", 2), "Basis Data Lanjut", "Ani Wijaya", 2018)
  b3 = book(gen_id("B", 3), "Jaringan Komputer", "Citra Dewi", 2015)
  b4 = book(gen_id("B", 4), "Kecerdasan Buatan", "Doni Pratama", 1970)
  b5 = book(gen_id("B", 5), "Rekayasa Perangkat Lunak", "Eka Putri", 2022)

  bc.add(b1)
  bc.add(b2)
  bc.add(b3)
  bc.add(b4)
  bc.add(b5)

  m1 = memberdata(gen_id("M", 1), "Andi Rahman", "Jl. Merdeka 10", "081234567890")
  m2 = memberdata(gen_id("M", 2), "Bela Sari", "Jl. Sudirman 25", "082345678901")
  m3 = memberdata(gen_id("M", 3), "Charlie Putra", "Jl. Gatot Subroto 5", "083456789012")

  ml.add_member(m1)
  ml.add_member(m2)
  ml.add_member(m3)

  return bc, ml

def menu():
  print("\n" + "=" * 40)
  print("SISTEM PERPUSTAKAAN")
  print("=" * 40)
  print("1. Lihat Semua Buku")
  print("2. Lihat Semua Anggota")
  print("3. Pinjam Buku")
  print("4. Kembalikan Buku")
  print("5. Laporan")
  print("6. Keluar")
  print("=" * 40)
  x = input("Pilih menu: ")
  return x

def show_books(bc):
  books = bc.get_all()
  print("\n" + "-" * 40)
  print("DAFTAR BUKU")
  print("-" * 40)
  for b in books:
    tmp = b["status"]
    print(f"  {b['id']} | {b['title']} | {b['author']} | {b['year']} | {tmp}")
  print("-" * 40)

def show_members(ml):
    members = ml.get_all_members()
    print("\n" + "-" * 40)
    print("DAFTAR ANGGOTA")
    print("-" * 40)
    for m in members:
        val = m["active"]
        if val == True:
            s = "Aktif"
        else:
            s = "Tidak Aktif"
        print(f"  {m['id']} | {m['name']} | {s}")
    print("-" * 40)

def main():
  bc, ml = setup()
  tm = transactionManager(bc, ml)

  while True:
    choice = menu()
    if choice == "1":
      show_books(bc)
    elif choice == "2":
      show_members(ml)
    elif choice == "3":
      mid = input("ID Anggota: ")
      bid = input("ID Buku: ")
      result = tm.process_borrow(mid, bid)
      if result == True:
        print("Buku berhasil dipinjam!")
      else:
        print("Gagal meminjam buku.")
    elif choice == "4":
      mid = input("ID Anggota: ")
      bid = input("ID Buku: ")
      d = input("Tanggal pinjam (YYYY-MM-DD): ")
      tm.process_return_and_fine(mid, bid, d)
    elif choice == "5":
      rg = reportGen(bc, ml, tm.get_log())
      rg.gen()
    elif choice == "6":
      print("Terima kasih!")
      break
    else:
      print("Menu tidak valid!")


if __name__ == "__main__":
  main()
