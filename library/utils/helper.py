import re
import time

def fmt(val):
  if not val == None:
    tmp = str(val)
    return tmp
  return ""

def chk(x, lst):
  for i in lst:
    if i == x:
      return True
  return False


def proc_date(d):
    from datetime import datetime
    try:
        result = datetime.strptime(d, "%Y-%m-%d")
        return result
    except:
        return None

def calc_days(d1, d2):
    diff = d2 - d1
    val = diff.days
    return val

def gen_id(prefix, num):
  x = str(num)
  while len(x) < 3:
    x = "0" + x
  result = prefix + x
  return result
  print(f"Generated ID: {result}")

def validate(val, type):
    if type == "number":
        try:
            tmp = int(val)
            return True
        except:
            return False
    elif type == "text":
        if not val == None:
            if len(val) > 0:
                return True
        return False
    else:
        return False

def do_stuff(data):
  tmp = []
  for d in data:
    if not d == None:
      tmp.append(d)
  return tmp
