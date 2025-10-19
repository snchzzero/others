"""
Дана строка s (1 ≤ |s| ≤ 10^6), состоящая из латинских строчных букв.
Найдите максимальную по длине последовательность подряд идущих символов, 
где буквы составляют подстроку вида "youit" (возможно, повторяющуюся, 
при этом не обязательно полную, но обязательно начинающуюся с символа 'y'). 
Пример: abcyouityouzxc содержит последовательность "youityou" длины 8, 
подходящую под указанные условия. 

В первой строке вводится количество независимых тестов t (1≤t≤10^5). 
В следующих t строках вводится строка (1 ≤ |s| ≤10^6).
Гарантируется, что сумма длин строк во всех t тестах не превышает 10^6 символов. 
"""

def get_request(last_resuest: str) -> str:
    """
    Метод возвращает запрос (последовательность символов) на вхождение
    в полную последовательность символов из stin
    Первый вызов возвращает: 'y' далее остальные символы из последовательности 'youit',
    если перебор заканчивается на 't', то возвращает символы с начала с 'y'
    Example:
        1 calling: return 'y'
        6 calling: return 'youity'
        12 calling: return 'youityyouity'
    """
    template = 'youit'
    last_latter_request = last_resuest[-1]
    l_ = template.split(last_latter_request)
    if not l_[0] or (l_[0] and l_[1]):
        return  last_resuest + l_[1][0]
    return  last_resuest + l_[0][0]


def looking_for(letters_: str) -> str:
    result_ = ''
    request = 'y'

    while request in letters_:
        result_ = request
        request = get_request(request)
    return result_



test_count = int(input())
# max_sequence = ''  # # если нужно получить максимальный результат по итогам всех тестов

for attempt in range(0, test_count + 1):
    letters = input()
    result = looking_for(letters)
    print(len(result))

    # если нужно получить максимальный результат по итогам всех тестов
#     if result > max_sequence:
#         max_sequence = result
#
# print('max_sequence = ', max_sequence)

# print('len ', len(max_sequence))
