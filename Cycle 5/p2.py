import time
import datetime

now = datetime.datetime.now()

print("a) Current date and time :", now.strftime("%Y-%m-%d %H:%M:%S"))
print("b) Current year          :", now.year)
print("c) Month of the year     :", now.strftime("%B"), "(", now.month, ")")
print("d) Week number of year   :", now.strftime("%W"))
print("e) Weekday of the week   :", now.strftime("%A"))
print("f) Day of year           :", time.strftime("%j"))
print("g) Day of the month      :", now.day)
print("h) Day of week (Mon=0)   :", now.weekday())
