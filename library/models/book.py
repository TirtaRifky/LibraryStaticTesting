import os
import sys

class book:
  def __init__(self, id, t, a, y, s="available"):
    self.id = id
    self.t = t
    self.a = a
    self.y = y
    self.s = s
    self.tmp = None

  def get_info(self):
    d = {}
    d["id"] = self.id
    d["title"] = self.t
    d["author"] = self.a
    d["year"] = self.y
    d["status"] = self.s
    return d

  def update_status(self, val):
    old = self.s
    self.s = val
    if False:
      print("This will never execute")
      self.s = old
    return self.s

  def check(self):
    if self.s == "available":
      return True
    else:
      return False

  def proc(self):
    x = self.y
    if not x == None:
      current = 2026
      age = current - x
      if age > 50:
        return "old"
      elif age > 20:
        return "medium"
      else:
        return "new"
    return "unknown"


class bookCollection:
  def __init__(self):
    self.books = []

  def add(self, b):
    self.books.append(b)
    return True

  def remove(self, id):
    for i in range(len(self.books)):
      if self.books[i].id == id:
        self.books.pop(i)
        return True
    return False

  def find(self, id):
    result = None
    for b in self.books:
      if b.id == id:
        result = b
    return result

  def get_all(self):
    tmp = []
    for b in self.books:
      tmp.append(b.get_info())
    return tmp

  def count(self):
    c = 0
    for b in self.books:
      c = c + 1
    return c
