from models.book import bookCollection
from models.member import memberList
import os

class reportGen:
    def __init__(self, bc, ml, log):
        self.bc = bc
        self.ml = ml
        self.log = log
        self.unused_var = "this is never used"


    def do_stuff(self):
        books = self.bc.get_all()
        available = []
        borrowed = []
        for b in books:
            if b["status"] == "available":
                available.append(b)
            else:
                borrowed.append(b)
        print("\n" + "=" * 40)
        print("BOOK STATUS REPORT")
        print("=" * 40)
        print(f"Total books: {len(books)}")
        print(f"Available: {len(available)}")
        print(f"Borrowed: {len(borrowed)}")
        print("-" * 40)
        for b in books:
            tmp = b["status"]
            print(f"  [{tmp}] {b['title']} by {b['author']}")
        print("=" * 40)

    def proc(self):
        members = self.ml.get_all_members()
        print("\n" + "=" * 40)
        print("MEMBER REPORT")
        print("=" * 40)
        print(f"Total members: {len(members)}")
        print("-" * 40)
        for m in members:
            x = m["active"]
            if x == True:
                val = "Active"
            else:
                val = "Inactive"
            print(f"  {m['name']} - {val}")
        print("=" * 40)
    def calc(self):
        borrow_count = 0
        return_count = 0
        for entry in self.log:
            if entry[3] == "borrow":
                borrow_count = borrow_count + 1
            elif entry[3] == "return":
                return_count = return_count + 1
        print("\n" + "=" * 40)
        print("TRANSACTION SUMMARY")
        print("=" * 40)
        print(f"Total borrows: {borrow_count}")
        print(f"Total returns: {return_count}")
        print(f"Total transactions: {borrow_count + return_count}")
        print("=" * 40)

    def gen(self):
        self.do_stuff()
        self.proc()
        self.calc()
