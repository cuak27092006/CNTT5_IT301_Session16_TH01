MIN_PRICE = 1000
MAX_PRICE = 500000


def make_items():
    return [
        ["Cà chua", 25000],
        ["Hành lá", 8000],
        ["Cà rốt", 22000],
        ["Khoai tây", 32000],
        ["Cải ngọt", 18000],
    ]


def _parse_int_price(value):
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        price = value
    elif isinstance(value, str):
        s = value.strip()
        if not s:
            return None
        if s.startswith(("+", "-")):
            if not s[1:].isdigit():
                return None
            price = int(s)
        else:
            if not s.isdigit():
                return None
            price = int(s)
    else:
        return None

    if MIN_PRICE <= price <= MAX_PRICE:
        return price
    return None


def _sort_key(item):
    name, price = item
    clean_name = name.strip()
    return (price, clean_name.casefold(), clean_name)


def sort_selection(items):
    copied = [[name, price] for name, price in items]
    n = len(copied)

    for i in range(n - 1):
        min_idx = i
        min_key = _sort_key(copied[min_idx])
        for j in range(i + 1, n):
            key_j = _sort_key(copied[j])
            if key_j < min_key:
                min_idx = j
                min_key = key_j
        if min_idx != i:
            copied[i], copied[min_idx] = copied[min_idx], copied[i]

    return copied


def add_item(items, name, price):
    clean_name = name.strip() if isinstance(name, str) else ""
    if not clean_name:
        return False, "Tên mặt hàng không được để trống"

    valid_price = _parse_int_price(price)
    if valid_price is None:
        return False, "Giá phải là số nguyên từ 1000 đến 500000"

    target = clean_name.casefold()
    for existing_name, _ in items:
        if existing_name.strip().casefold() == target:
            return False, f"Mặt hàng đã có: {clean_name}"

    items.append([clean_name, valid_price])
    return True, f"Đã thêm {clean_name}"


def update_price(items, name, new_price):
    clean_name = name.strip() if isinstance(name, str) else ""
    if not clean_name:
        return False, "Tên mặt hàng không được để trống"

    valid_price = _parse_int_price(new_price)
    if valid_price is None:
        return False, "Giá phải là số nguyên từ 1000 đến 500000"

    target = clean_name.casefold()
    for item in items:
        if item[0].strip().casefold() == target:
            item[1] = valid_price
            return True, f"Đã cập nhật {item[0]}"

    return False, f"Không có mặt hàng {clean_name}"


def cheapest_k(items, k):
    n = len(items)
    if n == 0 or isinstance(k, bool):
        return False, f"Số mặt hàng phải từ 1 đến {n}"

    if isinstance(k, int):
        k_val = k
    elif isinstance(k, str):
        s = k.strip()
        if not s.isdigit():
            return False, f"Số mặt hàng phải từ 1 đến {n}"
        k_val = int(s)
    else:
        return False, f"Số mặt hàng phải từ 1 đến {n}"

    if not (1 <= k_val <= n):
        return False, f"Số mặt hàng phải từ 1 đến {n}"

    return True, sort_selection(items)[:k_val]