#Menu choosing codes

menu = {"pizza": 1500.00, 
        "black forest": 3500.00, 
        "buger": 200.00,   
        "taco": 250.00, 
        "redbull": 70.00, 
        "minute made": 90.00,
        "soda": 90.00}
cart = []
price = []
full_cart = [cart, price]
guess = True
total = 0

print("---------- MENU ----------")
for key, value in menu.items():
    print(f"{key:20}: ksh {value:.2f}")

print("--- Enter product to your cart. ---")
while guess:
    me = input("Enter the product you want to buy(q to Quit)! ").lower()
    if me == "q":
        guess = False
    elif me in menu:
        cart.append(me)
        price.append(menu[me])
        total += menu[me]
        print(f"✅ {me} has been added to your cart.")
    else:
        print(f"❌ {me} is not in our menu.")

print(" ")
print("----- Your Cart -----")
for full in full_cart:
    for cad in full:
        print(cad, end=" ")
    print()

print(" ")
print("--- Total price ---")
print(f"   = {total}")