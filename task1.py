def find_winners(receipts_list: list) -> tuple:

    """Функция принимает список номеров чеков покупателей
    и возвращает список с каждым третьим номером чеков (победителей)
    и количество победителей"
    """

    count = 0
    winners = []

    for i, r in enumerate(receipts_list, start=1):
        if i % 3 == 0:
            winners.append(r)
            count += 1

    result = winners, count

    return result


if __name__ == '__main__':
    receipts = [123, 145, 346, 246, 235, 166, 112, 351, 436]
    find_winners(receipts)