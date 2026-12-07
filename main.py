from add_subtract import add, subtract
from multiply_divide import multiply, divide


def main():
    print("Консольный калькулятор")
    print("Версия: 0.1.0")

    while True:
        print("\nМеню калькулатора:")
        print("1. Сложение")
        print("2. Вычитание")
        print("3. Умножение")
        print("4. Деление")
        print("0. Выход")

        choice = input("Выберите операцию: ").strip()

        if choice == "0":
            print("Выход")
            break

        if choice not in {"1", "2", "3", "4"}:
            print("Ошибка: выберите пункт от 0 до 4.")
            continue

        try:
            a = float(input("Введите первое число: "))
            b = float(input("Введите второе число: "))
        except ValueError:
            print("Ошибка: введите корректные числа.")
            continue

        if choice == "1":
            print("Результат:", add(a, b))
        elif choice == "2":
            print("Результат:", subtract(a, b))
        elif choice == "3":
            print("Результат:", multiply(a, b))
        elif choice == "4":
            print("Результат:", divide(a, b))


if __name__ == "__main__":
    main()
