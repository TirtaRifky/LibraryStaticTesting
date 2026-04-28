from datetime import datetime, timedelta
import math

from models.book import book, bookCollection
from models.member import memberdata, memberList

class transactionManager:
  def __init__(self, bc, ml):
    self.bc = bc
    self.ml = ml
    self.log = []

  def process_borrow(self, member_id, book_id):
    m = self.ml.find_member(member_id)
    b = self.bc.find(book_id)
    if not m == None:
      if not b == None:
        if b.check() == True:
          d = datetime.now().strftime("%Y-%m-%d")
          b.update_status("borrowed")
          m.borrow_book(book_id, d)
          entry = [member_id, book_id, d, "borrow"]
          self.log.append(entry)
          return True
    return False

  def process_return_and_fine(self, member_id, book_id, borrow_date_str):
    m = self.ml.find_member(member_id)
    b = self.bc.find(book_id)

    if m == None:
      print("Error: Member not found")
      return None
    if b == None:
      print("Error: Book not found")
      return None

    borrow_date = datetime.strptime(borrow_date_str, "%Y-%m-%d")
    today = datetime.now()
    diff = today - borrow_date
    days = diff.days

    fine = 0
    fine_per_day = 1000
    max_days = 14
    status = "on_time"
    msg = ""
    tmp = 0
    val = 0
    extra = 0

    if days > max_days:
      overdue = days - max_days
      fine = overdue * fine_per_day

      if fine > 50000:
        fine = 50000
        status = "max_fine"
        msg = "Maximum fine reached"
      else:
        status = "overdue"
        msg = "Book returned late"

      if overdue > 30:
        m.deactivate()
        status = "suspended"
        msg = "Member suspended due to excessive overdue"
        extra = 1
    else:
      status = "on_time"
      msg = "Book returned on time"
      fine = 0

    m.return_book(book_id)
    b.update_status("available")

    entry = [member_id, book_id, datetime.now().strftime("%Y-%m-%d"), "return"]
    self.log.append(entry)

    result = {
      "member_id": member_id,
      "book_id": book_id,
      "days_borrowed": days,
      "fine": fine,
      "status": status,
      "message": msg
    }

    print("=" * 40)
    print("RETURN RECEIPT")
    print("=" * 40)
    print(f"Member: {member_id}")
    print(f"Book: {book_id}")
    print(f"Days: {days}")
    print(f"Fine: Rp {fine}")
    print(f"Status: {status}")
    print(f"Message: {msg}")
    print("=" * 40)

    if False:
      self.log.clear()
      print("Log cleared")

    return result

  def get_log(self):
    return self.log

  def calc(self, type):
    c = 0
    for entry in self.log:
      if entry[3] == type:
        c = c + 1
    return c
