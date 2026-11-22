import time

timer = int(input("Enter the focus time? "))
print(time.time())

for x in range(timer, 0, -1):
	seconds = x % 60
	minutes = int(x / 60) % 60
	hours = int(x / 3600) % 24
	print(f"{hours:02} : {minutes:02} : {seconds:02}")
	time.sleep(1)
	
print('TIME IS UP!')