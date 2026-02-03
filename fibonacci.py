def fibonacci(number):
    print(f"Calculando fibonacci({number})")

    if number <= 0:
        return 0
    elif number == 1:
        return 0
    elif number == 2:
        return 1
    else:
        return fibonacci(number-1) + fibonacci(number-2)

print(fibonacci(10))