# Напишите декоратор @remember_last, который запоминает результат последнего вызова функции и:
# если функция вызывается с теми же аргументами → возвращает сохранённый результат, не вызывая саму функцию заново;
# если аргументы новые → выполняет функцию и обновляет сохранённое значение.
#
# @remember_last
# def slow_add(a, b):
#     print("Функция реально считается...")
#     return a + b
#
# print(slow_add(2, 3))   # печатает "Функция реально считается..." → 5
# print(slow_add(2, 3))   # без печати → 5 (взято из памяти)
# print(slow_add(4, 5))   # снова считает → 9
# print(slow_add(4, 5))   # из памяти → 9


def remember_last(input_func):
    last_args = None
    last_kwargs = None
    last_result = None

    def output_func(*args, **kwargs):
        nonlocal last_args, last_kwargs, last_result
        if args == last_args and kwargs == last_kwargs:
            return last_result
        last_result = input_func(*args, **kwargs)
        last_args, last_kwargs = args, kwargs
        return last_result

    return output_func


@remember_last
def slow_add(numb1, numb2):
    print("Result's counting")
    return numb1 + numb2


print(slow_add(2, 3))
print(slow_add(2, 3))
print(slow_add(4, 5))
print(slow_add(4, 5))
