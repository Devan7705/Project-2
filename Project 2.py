print("Welcome to the Pattern Generator and Number Analyzer!")


while True:
    print("Select an option:")
    print("1. Generate a Pattern")
    print("2. Analyze a Range of Numbers")
    print("3. Exit")

    inp=(input("Enter your choice: "))


    match inp:
        case "1":
            n=int(input("Enter number of rows for the pattern: "))

            for i in range(1,n+1):
                for j in range(1,i+1):
                    print("*",end=" ")
                print()

        case "2":
            n1=int(input("Enter the start of the range: "))
            n2=int(input("Enter the end of the range: "))
            sum=0
            for a in range(n1,n2+1):
                if a%2== 0:
                    print("Number",a,"is","Even")
                elif a%2!=0:
                    print("Number",a,"is","Odd")
                sum += a
            print("Sum of all numbers from",n1,"to",n2,"is:",sum)

        case "3":
            break

        case _:
            print("Invalid input")
print("Exiting the program.Goodbye!")





