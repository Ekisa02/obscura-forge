from typing import List


def int_to_dec(i: int) -> str:
    return str(int(i))


def dec_to_int(s: str) -> int:
    s = s.strip()
    return int(s)


def ints_to_dec_list(xs: List[int]) -> List[str]:
    return [int_to_dec(x) for x in xs]


def dec_list_to_ints(xs: List[str]) -> List[int]:
    return [dec_to_int(x) for x in xs]
