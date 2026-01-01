import numpy as np
import random

#چک کردن عدد بودن ورودی طول
def get_inr():
    while True:
        try:
            return int(input("enter the height: "))
        except ValueError:
            print("it's not an integer!")


#همچنین چک کردن ورودی عرض
def get_inc():
    while True:
        try:
            return int(input("enter the width: "))
        except ValueError:
            print("it's not an integer!")


#برای اینکه حجم گرید زیاد نشود, پس اندازه های گرید را بین 4 تا 10 فقط ورودی میگیریم #تفییر کرد!
def check_s(x,y): 
    while True:
          if 3 <= x <= 20 and 3 <= y <= 20:
              return x,y
          else:
              print("due to space management, please enter the dimentions between 3 to 20!")
              x = get_inr()
              y = get_inc()


#محدودیت تعداد موانع
def check_ob(x,y):
    while True:
        try:
            ob = int(input(f"how many obstacles do you want (from 0 to {(x*y- 3)})? "))
        except ValueError:
            print("it's not an integer!")
        else:
            if 0 > int(ob) or int(ob) > (x*y- 3) :
                print("invalid number,try again! ")
            else:
                return ob
            
def get_lr(x):
    while True:
        try:
            st = int(input(f"***************************\nenter the starting height: \n(brtween 0 and {x-1})\n "))
        except ValueError:
            print("it's not an integer!")
        else:
            if 0 > int(st) or int(st) > x-1 :
                print("invalid number,try again! ")
            else:
                return st


#همچنین چک کردن ورودی عرض
def get_lc(y):
    while True:
        try:
            st = int(input(f"***************************\nenter the starting width: \n(brtween 0 and {y-1})\n "))
        except ValueError:
            print("it's not an integer!")
        else:
            if 0 > int(st) or int(st) > y-1 :
                print("invalid number,try again! ")
            else:
                return st