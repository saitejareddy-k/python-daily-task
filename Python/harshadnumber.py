num = int(input("Enter a number: "))

if num <= 0:
    print("Enter a positive number")
else:
    temp = num
    total = 0

    while temp > 0:
        total += temp % 10   # add last digit
        temp //= 10          # remove last digit

    if num % total == 0:
        print(num, "is a Harshad number")
    else:
        print(num, "is not a Harshad number")