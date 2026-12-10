def align(text, width, path=None):
    p = [] if path is None else path
    p.append(1)
    if not isinstance(text, str):
        p.extend([2, 9])
        raise ValueError("TEXT")
    p.append(3)
    if type(width) is not int:
        p.extend([2, 9])
        raise ValueError("WIDTH_TYPE")
    p.append(4)
    if width < 0:
        p.extend([2, 9])
        raise ValueError("WIDTH_RANGE")
    p.append(5)
    if width > 100:
        p.extend([2, 9])
        raise ValueError("WIDTH_RANGE")
    p.append(6)
    result = text
    while len(result) < width:
        p.extend([7, 6])
        result = " " + result
    p.extend([8, 9])
    return result

if __name__ == "__main__":
    try:
        text = input("Text: ")
        width = int(input("Width (0..100): "))
        print("Result:", repr(align(text, width)))
    except ValueError as exc:
        print("Error:", exc)
