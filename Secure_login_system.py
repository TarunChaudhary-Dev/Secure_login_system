Password = "Passprogram"
attampts_counts = 0
max_attampts = 3

while attampts_counts < max_attampts:

    user_pass = input("Enter pasward : ")

    if user_pass == Password:
        print(f"login seccuss")
        break
    else:
        attampts_counts += 1
        print("Wrong Pass Try Again")

if attampts_counts == max_attampts:
    print(f"Account Locked , {attampts_counts} Wrong Atamptes")



    