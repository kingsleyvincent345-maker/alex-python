

















# elif  statement
# syntax:
# if condition1:
#           code executes if condition is true
# elif condition2:
#           code executes if condition is true
# elif condition3:
#            code executes if condition is true
# else:
#            code executes if condition are false   


# ATM machine
accbalance = 5000000000

withdrawn_amt = int(input("How much do you want to withdraw: "))

if withdrawn_amt >= accbalance:
    print("insuffcient funds")

else:
    print("You withdrew:", withdrawn_amt)
    accbalance = accbalance - withdrawn_amt
    print("Your account balance is:", accbalance)








    #  #   logical operators
    #  is_raining = True #False
    # if not is_raining:
    #     print("You can't go outside")
    #     else:
    #         print("You can go outside ")

    #         print(not is_raining)   