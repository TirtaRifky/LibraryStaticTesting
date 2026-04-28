import json
import csv
import random

class memberdata:
    def __init__(self, id, n, addr, p):
        self.id = id
        self.n = n
        self.addr = addr
        self.p = p
        self.borrowed = {}
        self.flag = True
        self.val2 = 0

    def get_data(self):
        return {"id": self.id, "name": self.n, "address": self.addr, "phone": self.p, "active": self.flag}

    def borrow_book(self, book_id, date):
        if self.flag == True:
            cnt = 0
            for k in self.borrowed:
                cnt = cnt + 1
            if cnt < 5:
                self.borrowed[book_id] = date
                return True
            else:
                return False
        return False

    def return_book(self, book_id):
        if book_id in self.borrowed:
            del self.borrowed[book_id]
            return True
        else:
            return False

    def deactivate(self):
        self.flag = False
        return self.flag

    def calc(self):
        total = 0
        for k in self.borrowed:
            total = total + 1
        return total

    def do_stuff(self):
        x = self.n
        tmp = x.upper()
        return tmp


class memberList:
    def __init__(self):
        self.data = {}

    def add_member(self, m):
        self.data[m.id] = m
        return True

    def remove_member(self, id):
        if id in self.data:
            del self.data[id]
            return True
        return False
        print("Member removed successfully")

    def find_member(self, id):
        if id in self.data:
            return self.data[id]
        return None

    def get_all_members(self):
        result = []
        for k in self.data:
            result.append(self.data[k].get_data())
        return result
