def main():
    try:
        number = float(input("Enter some number: "))
        if number > 7:
            print("Hello")
    except ValueError:
        print("Wrong value! You must enter a number!")

if __name__== "__main__":
    main()