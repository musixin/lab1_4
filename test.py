from lib import count_common_elements


def main():
    print("Тестирование функции count_common_elements из модуля lib.py\n")

    test_cases = [
        ([1, 2, 3], [2, 3, 4], [3, 2, 5]),       # Общие: 2, 3
        ([10, 20, 30], [40, 50, 60]),            # Общих нет
        (['a', 'b', 'c'], ['b', 'c', 'd'], ['c', 'b', 'x']),  # Общие: b, c
        ([1, 1, 1], [1, 2, 3], [1, 4, 5]),       # Общий: 1
        ([5, 6, 7], [5, 6, 7], [5, 6, 7])        # Все одинаковые
    ]

    for i, case in enumerate(test_cases, start=1):
        result = count_common_elements(*case)
        print(f"Тест {i}: количество общих элементов = {result}")

    print("\nТестирование завершено.")


if __name__ == "__main__":
    main()