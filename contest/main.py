def array_diff(a: list, b: list) -> list:
    b_set = set(b)
    return [item for item in a if item not in b_set]


def sum_pairs(nums: list, s: int) -> list:

    seen = set()
    for x in nums:
        complement = s - x
        if complement in seen:
            return [complement, x]
        seen.add(x)
    return None

def remove_duplicate_ids(obj: dict) -> dict:

    sorted_keys = sorted(obj.keys(), key=int, reverse=True)
    occupied = set()
    result = {}

    for key in sorted_keys:
        unique_list = []
        seen_in_current = set()
        for ch in obj[key]:
            if ch not in seen_in_current:
                seen_in_current.add(ch)
                unique_list.append(ch)

        filtered_list = []
        for ch in unique_list:
            if ch not in occupied:
                filtered_list.append(ch)
                occupied.add(ch)

        result[key] = filtered_list

    return result

def lazy(n: int):

    def decorator(func):
        counter = 0

        def wrapper(*args, **kwargs):
            nonlocal counter
            counter += 1

            if n > 0:
                if (counter - 1) % n == 0:
                    return func(*args, **kwargs)
                else:
                    return None
            else:
                m = -n
                if counter % m == 0:
                    return None
                else:
                    return func(*args, **kwargs)
                
        return wrapper
    return decorator