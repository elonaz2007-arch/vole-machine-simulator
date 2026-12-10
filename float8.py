class Float8OverflowError(Exception):
    pass


def _normalize(sign: int, exponent: int, mantissa: int) -> int:
    if mantissa == 0:
        return 0

    while mantissa >= 16:
        mantissa >>= 1
        exponent += 1

    while mantissa < 8:
        mantissa <<= 1
        exponent -= 1

    if exponent > 7:
        raise Float8OverflowError("FLOAT OVERFLOW")

    if exponent < 0:
        return 0

    return (sign << 7) | (exponent << 4) | mantissa


def decode_float8(value: int) -> float:
    if not isinstance(value, int) or not 0 <= value <= 255:
        raise ValueError("value, 0–255 aralığında bir int olmalı")

    sign = (value >> 7) & 1
    exponent_bits = (value >> 4) & 0b111
    mantissa_bits = value & 0b1111

    if mantissa_bits == 0:
        return 0.0

    exponent = exponent_bits - 4
    mantissa = mantissa_bits / 16
    number = mantissa * (2.0 ** exponent)

    return -number if sign else number


def float8_add(a: int, b: int) -> int:
    if not isinstance(a, int) or not 0 <= a <= 255:
        raise ValueError("a, 0–255 aralığında bir int olmalı")

    if not isinstance(b, int) or not 0 <= b <= 255:
        raise ValueError("b, 0–255 aralığında bir int olmalı")

    sign_a = (a >> 7) & 1
    exponent_a = (a >> 4) & 0b111
    mantissa_a = a & 0b1111

    sign_b = (b >> 7) & 1
    exponent_b = (b >> 4) & 0b111
    mantissa_b = b & 0b1111

    a = _normalize(sign_a, exponent_a, mantissa_a)
    b = _normalize(sign_b, exponent_b, mantissa_b)

    sign_a = (a >> 7) & 1
    exponent_a = (a >> 4) & 0b111
    mantissa_a = a & 0b1111

    sign_b = (b >> 7) & 1
    exponent_b = (b >> 4) & 0b111
    mantissa_b = b & 0b1111

    if exponent_a > exponent_b:
        mantissa_b >>= exponent_a - exponent_b
        exponent = exponent_a
    elif exponent_b > exponent_a:
        mantissa_a >>= exponent_b - exponent_a
        exponent = exponent_b
    else:
        exponent = exponent_a

    signed_a = -mantissa_a if sign_a else mantissa_a
    signed_b = -mantissa_b if sign_b else mantissa_b
    total = signed_a + signed_b

    if total == 0:
        return 0

    result_sign = 1 if total < 0 else 0
    return _normalize(result_sign, exponent, abs(total))