hours = float(input("Weekly hours:"))
per_hour = float(input("Pay per hour:"))
standard = 44
over_standard=  hours-standard
pay = standard * per_hour + over_standard * per_hour * 1.5
print("Final: ", pay)