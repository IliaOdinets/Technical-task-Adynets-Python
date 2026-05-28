def main():
    try:
        n = int(input("Enter array size: "))
        numbers = []
        for i in range(n):
            num = int(input(f"Number {i+1}: "))
            numbers.append(num)
        multiples = [num for num in numbers if num % 3 == 0]
        print("Multiples of 3: ", multiples)  
    except ValueError:
            print("Wrong value!")

if __name__ == "__main__":
    main()