print("=== Умный калькулятор ===")

num1 = float(input("Введите первое число: "))
num2 = float(input("Введите второе число: "))

print("Выберите операцию:")
print("+")
print("-")
print("*")
print("/")

operation = input("Введите операцию: ")

if operation == "+":
    result = num1 + num2
    print("Результат:", result)

elif operation == "-":
    result = num1 - num2
    print("Результат:", result)

elif operation == "*":
    result = num1 * num2
    print("Результат:", result)

elif operation == "/":
    if num2 == 0:
        print("Ошибка: на ноль делить нельзя!")
    else:
        result = num1 / num2
        print("Результат:", result)

else:
    print("Неизвестная операция!")