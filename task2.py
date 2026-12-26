def pairs(boys_list: list, girls_list: list) -> str:

    """Функция принимает два списка имён, сортирует их по алфавиту и возвращает либо пару(ы),
    либо сообщение "Кто-то может остаться без пары!"
    """

    result = ""

    if len(boys_list) == len(girls_list):
        boys_girls = list(zip(sorted(boys_list), sorted(girls_list)))
        spisok = []
        for b in boys_girls:
            spisok.append(" и ".join(b))
        result = ", ".join(spisok)
    else:
        result = "Кто-то может остаться без пары!"

    return result


if __name__ == '__main__':
    boys = ['Peter', 'Alex', 'John', 'Arthur', 'Richard']
    girls = ['Kate', 'Liza', 'Kira', 'Emma', 'Trisha']
    pairs(boys, girls)