"""Дополнительно к работе 9: рекурсия vs итерация."""


def factorial(number):
    """Аргумент — целое число от 0 до 20."""
    if number == 0:
        return 1
    return number * factorial(number - 1)


def factorial_iterative(number):
    result = 1
    for value in range(2, number + 1):
        result *= value
    return result


if __name__ == "__main__":
    assert factorial(0) == 1
    assert factorial(5) == 120
    for number in range(0, 21):
        assert factorial(number) == factorial_iterative(number), number
    print("Рекурсивная и итеративная версии совпадают для 0–20")
    print("Трассировка factorial(3):")
    print("  вызовы: 3 -> 2 -> 1 -> 0")
    print("  возвраты: 1 -> 1 -> 2 -> 6")
