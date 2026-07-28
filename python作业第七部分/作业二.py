import datetime
#1:
print(datetime.datetime.now())
#2:
now_time = datetime.datetime.now()
print(now_time.strftime('%Y:%m:%d--%H:%M:%S'))
#3:
a = datetime.datetime(2024,5,20)
b = datetime.datetime(2024,9,6)
print(b-a)

print(f'{(b-a).days} days')
#4:
b = datetime.datetime(2024,9,6)
print(b + datetime.timedelta(days=-3))
#5:
now_time = datetime.datetime.now()
print(now_time.strftime('%A'))