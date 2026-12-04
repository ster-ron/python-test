#Here are codes related in calculating compound interest and any other related calculation work
 
print("----- PERSONAL FINANCE -----")
print("")
print("""As your financial advicer you should spend 
50% of your income to your needs, 
30% to your wants and save the remaining 20% """)

needs = ["Food                   - Need", 
         "Rent                   - Need", 
		 "Clothing               - Need"]

want = ["Fun and Entertainment   - Want", 
        "Shopping                - Want"]

for e in needs, want:
	for g in e:
		print(g)
	print()

income = input("Please enter your income: $ ")
save = 0


while True:
	if not income.isdigit():
		print("❌Invalid input.")
		print('Please enter digits only')
		income = input("Please enter your income: $ ")
	else:
		income = float(income)
		savings = float((income * 20) / 100)
		break

inc_quiz = input("Have you touched your income? (y/n for Yes or No)").lower()

while True:
	if inc_quiz == "y":
		bul = False
		break
	elif inc_quiz == "n":
		bul = True
		break
	else:
		print("❌Invalid answer")
		print("Enter 'y' for 'Yes' or 'n' for 'No'")
		inc_quiz = input("Have you touched your income? (y/n for Yes or No)").lower()

while bul:
	print("""Great! You haven't touched your income yet.
	 I'd advice you to take my initial spending strategy. """)
	do_dont = input("Are you willing to let me help you with your spendings? (y/n for Yes/No)").lower()
	if do_dont == "y":
		print(f"Lets save the 20% first. which is $ {savings}")
		sa = input("Do you agree with that? (y/n Yes/No) ").lower()
		if sa == "y":
			save = savings
			print(f"Okay lets get to it then. You should save $ {save}")
			bul = False
		elif sa == "n":
			saa = input("Okay! Do want to customize your saving then? (y/n Yes/No)").lower()
			if saa == "y":
				cus = input("Okay then, what will be your savings amount? (Enter digits only)").lower()
				while True:
					if not cus.isdigit():
						print("Enter digits only.")
						cus = input("Okay then, what will be your savings amount? (Enter digits only)").lower()
					else:
						cus = int(cus)
						if cus >=  income:
							print("""This is an unrealistic value. 
							The amount you've entered is greater than your income.""")
							cus = input("Okay then, what will be your savings amount? (Enter value that's less than your income)").lower()
						else:
							save = int(cus)
							print(f"Okay! $ {save} it is.")
							bul = False
							break
			elif saa == "n":
				saaq = input(f"Okay then shall we get going with $ {savings} as the amount you'll save? (y/n No if you have a change of mind on me helping you out)").lower()
				while True:
					if saaq == "y":
						save = savings
						print(f"Okay lets get to it then. You should save $ {save}")
						bul = False
						break
					elif saaq == "n":
						bul = False
						break
					else:
						print("❌Invalid answer")
						print("Enter 'y' for 'Yes' or 'n' for 'No'")
						saaq = input(f"Okay then shall we get going with $ {savings} as the amount you'll save? (y/n No if you have a change of mind on me helping you out)").lower()
			else:
				print("❌Invalid answer")
				print("Enter 'y' for 'Yes' or 'n' for 'No'")
				saa = input("Okay! Do want to customize your saving then? (y/n Yes/No)").lower()
		else:
			print("❌Invalid answer")
			print("Enter 'y' for 'Yes' or 'n' for 'No'")
			sa = input("Do you agree with that? (y/n Yes/No) ").lower()
	elif do_dont == "n":
		bul = False
	else:
		print("❌Invalid answer")
		print("Enter 'y' for 'Yes' or 'n' for 'No'")
		do_dont = input("Are you willing to let me help you with your spendings? (y/n for Yes/No)").lower()


rem = (income - save)
print(f"You remaind with $ {rem}")
note = input("Pleas enter what you have spent on: ")
spending = input(f"Please enter how much {note} cost: $ ")


		
if not spending.isdigit():
	print('Please enter digits only')
	while not spending.isdigit():
		spending = input("Please enter how mush {note} cost: $ ")
else:
	spending = float(spending)


print(f"Your income is $ {income}")
print(f"Your spending is $ {spending}")
print(f"You remaind with $ {rem}")
print(f"🪙  Your savings should be $ {savings} even before spending your income.")