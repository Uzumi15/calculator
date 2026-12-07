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


if __name__ == "__main__":
    main()