import math

height = input("Enter the height of the tringle (q if it is unknown): ")
width = input("Enter the width of the triangle (q if unknown): ")
hypotenus = input("Enter the hypotenus (q if unknown): ")

unknown = "unknown"
bul = True

while True:
    if not height.isdigit() and not height.isdigit() != "q":
        print("❌ Invalid input")
        print("Enter digits only or q if height is unknown")
        height = input("Enter the height of the tringle (q if it is unknown): ")
    elif  height == "q":
        unknown = "height"
        break  
    else :
        height = float(height)
        break

while True:
    if not width.isdigit() and not width.isdigit() != "q":
        print("❌ Invalid input")
        print("Enter digits only or q if width is unknown")
        width = input("Enter the width of the tringle (q if it is unknown): ")
    elif  width == "q":
        unknown = "width"
        break  
    else :
        width = float(height)
        break

while True:
    if not hypotenus.isdigit() and not hypotenus.isdigit() != "q":
        print("❌ Invalid input")
        print("Enter digits only or q if hypotenus is unknown")
        hypotenus = input("Enter the hypotenus of the tringle (q if it is unknown): ")
    elif  hypotenus == "q":
        unknown = "hypotenus"
        break  
    else :
        hypotenus = float(height)
        break

while bul:
    if height == "q":
        height = math.sqrt((width ** 2) + (hypotenus ** 2 ))
        break
    elif width == "q":
         width = math.sqrt((height ** 2) + (hypotenus ** 2 ))
