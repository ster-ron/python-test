#import tkinter  as tk

#root = tk.Tk()
#root.title("My App")

#def clicked():
#    print("Button Clicked!")
#button = tk.Button(root, text = "Click Me", bg="blue", fg="White", font=("Arial", 14), command=clicked)
#button.pack()


#root.mainloop()

#def greet():
#    print("Hello!")

#greet()
#from unicodedata import name

one  = ["        *        ",
        "       ***       ",
        "      *****      ",
        "     *******     ",
        "    *********    ",
        "   ***********   ",
        "  *************  ",
        " *************** ",
        "*****************"]


tree = ["      |||||      ",
        "      |||||      "]

for e in one, tree:
    for g in e:
        print(g)




price = float(input("Enter your price: "))
tax_rate = float(input("Enter tax_rate: "))
discount = float(input("Enter discount: "))

def calc(price, tax_rate, discount):
    tax = price * tax_rate
    final_price = price + tax -discount
    print(f"Price is ${final_price}")

calc(price, tax_rate, discount)
