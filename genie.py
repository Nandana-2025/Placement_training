print("-------------------------------------------------------------------------------------------------------")
print("                                         GENIE                                                          ")
print("-------------------------------------------------------------------------------------------------------")
print("                        HI IAM A GENIE AND I CAN PREDICT ANY NUMBER YOU THINK                        ")
print()
print("                 Give me a range, starting number and ending number:" )
low=int(input("Enter the start number: "))
high=int(input("Enter the ending number: "))
print("------------------------------------------------------------------------------------------------------------")
print("::::::::::::::::::::::Now think a number in this range::::::::::::::::::")
i=input("Say YES when you are ready!...............")
if i=="YES":
    while low<high:
        mid=(low+high)//2
        print(f"Is your number is {mid}")
        ans=input("Enter y=Yes,h=Higher,l=lower")
        if ans=="y":
            print("🎉 Yay! I guessed your number:", mid)
            break
        elif ans=="h":
            low=mid+1
        elif ans=="l":
            high=mid-1
        else:
            print("Something went wrong. Please check your answers")


