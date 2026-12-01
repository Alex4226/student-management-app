def selection_sort(lst, key=lambda x: x, reverse=False):
    n = len(lst)

    for i in range(n - 1):
        idx = i
        for j in range(i + 1, n):
            if key(lst[j]) < key(lst[idx]):
                idx = j

        if idx != i:
            lst[i], lst[idx] = lst[idx], lst[i]

    if reverse:
        lst.reverse()

    return lst


def shake_sort(lst, key=lambda x: x, reverse=False):
    left = 0
    right = len(lst) - 1

    while left < right:
        # stânga → dreapta
        for i in range(left, right):
            if key(lst[i]) > key(lst[i + 1]):
                lst[i], lst[i + 1] = lst[i + 1], lst[i]
        right -= 1

        # dreapta → stânga
        for i in range(right, left, -1):
            if key(lst[i]) < key(lst[i - 1]):
                lst[i], lst[i - 1] = lst[i - 1], lst[i]
        left += 1

    if reverse:
        lst.reverse()

    return lst


def sortare_generala(option, lst, key=lambda x: x, reverse=False):
    if option == "shake":
        return shake_sort(lst, key=key, reverse=reverse)
    elif option == "selection":
        return selection_sort(lst, key=key, reverse=reverse)