def ft_filter(func, iterable) -> list:
    if func is None:
        return [i for i in iterable if i]
    return [i for i in iterable if func(i)]
