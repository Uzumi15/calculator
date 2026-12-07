from add_subtract import add, subtract
from multiply_divide import multiply, divide

def main():
    print("Консольный калькулатор")
    print("Версия: 0.1.0")

    while True:
        print("\nМеню калькулатора:")
        print("1. Сложение")
        print("2. Вычетание")
        print("3. Умножение")
        print("4. Деление")
        print("0. Выход")

        choice = input("выберите опирацию: ")

        if choice == "0":
            print("Выход")
            break

        a = input("Введите первое число: ")
        b = input("Введите второе число: ")

        if choice == "1":
            print("результат: ", add(a, b))
        elif choice == "2":
            print("результат: ", subtract(a, b))
        elif choice == "3":
            print("результат: ", multiply(a, b))
        elif choice == "4":
            print("результат: ", divide(a, b))
if __name__ == "__main__":
    main()