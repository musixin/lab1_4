def count_common_elements(*lists: list) -> int:
    if not lists:
        return 0

    common_elements = set(lists[0])

    for lst in lists[1:]:
        common_elements &= set(lst)

    return len(common_elements)
