         
# a = input("Enter First Number:--->").strip()
# b = input("Enter second Number:--->").strip()
# c = input("Enter Third Number:--->").strip()

# # sign hatao aur ek dot hatao, phir check karo ki bacha hua sirf digits hai
# if a.lstrip("+-").replace(".", "", 1).isdigit() and b.lstrip("+-").replace(".", "", 1).isdigit() and c.lstrip("+-").replace(".", "", 1).isdigit():

#     # original input bacha ke rakho (print ke liye)
#     a_show = a
#     b_show = b
#     c_show = c

#     # comparison ke liye number banao
#     a = float(a)
#     b = float(b)
#     c = float(c)

#     if a > b and a > c:
#         print("first number is largest number:--->", a_show)

#     elif b > a and b > c:
#         print("second number is largest number:--->", b_show)

#     elif c > a and c > b:
#         print("Third number is largest number:--->", c_show)

#     elif a == b == c:
#         print("All number are same")

#     elif a == b:
#         print("First and Second are same number")

#     elif a == c:
#         print("First and Third are same number")

#     elif b == c:
#         print("Second and third are same number")

# else:
#     print("Invalid number")


# a = input("Enter First Number:--->").strip()
# b = input("Enter second Number:--->").strip()
# c = input("Enter Third Number:--->").strip()

# if all(x.lstrip("+-").replace(".", "", 1).isdigit() for x in (a, b, c)):
#     x, y, z = float(a), float(b), float(c)

#     if x == y == z:
#         print("Teeno number same hain:--->", a)

#     elif x == y and x > z:
#         print("First aur second number same hain aur sabse bade hain:--->", a)
#     elif x == z and x > y:
#         print("First aur third number same hain aur sabse bade hain:--->", a)
#     elif y == z and y > x:
#         print("Second aur third number same hain aur sabse bade hain:--->", b)

#     else:
#         print("Largest number are:--->", max(a, b, c, key=float))
# else:
#     print("Invalid number")





# a = input("enter the word:--->")


# w = a[::-1]

# if a == w:
#     print("palidrome")

# else:
#     print("not palidrome")





