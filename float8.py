class Float8OverflowError(Exception):
    """Float8 toplaması temsil edilebilir en büyük üssü aşınca kullanılır."""


def _normalize(sign: int, exponent: int, mantissa: int) -> int:
    """İşaret, üs ve mantissayı normalleştirip 8 bitlik sonucu oluşturur."""
    if mantissa == 0:
        return 0

    # 4 bitlik mantissaya sığdır; sağa kaydırırken yuvarlama yapma.
    while mantissa >= 16:
        mantissa >>= 1
        exponent += 1

    # Normalleştirilmiş mantissanın ilk biti 1 olmalı.
    while mantissa < 8:
        mantissa <<= 1
        exponent -= 1

    # Üs alanı 3 bit: kodlanmış üs 0–7, gerçek üs -4–3.
    if exponent > 7:
        raise Float8OverflowError("FLOAT OVERFLOW")
    if exponent < 0:
        return 0

    return (sign << 7) | (exponent << 4) | mantissa


def float8_add(a: int, b: int) -> int:
    """İki kodlanmış 8 bit float8 değerini toplar; sonucu yine kodlanmış int döndürür."""
    if not isinstance(a, int) or not 0 <= a <= 255:
        raise ValueError("a, 0–255 aralığında bir int olmalı")
    if not isinstance(b, int) or not 0 <= b <= 255:
        raise ValueError("b, 0–255 aralığında bir int olmalı")

    # Her değeri işaret, üs ve mantissa alanlarına ayır.
    sign_a = (a >> 7) & 1
    exponent_a = (a >> 4) & 0b111
    mantissa_a = a & 0b1111

    sign_b = (b >> 7) & 1
    exponent_b = (b >> 4) & 0b111
    mantissa_b = b & 0b1111

    # Girdiler normalleştirilmemişse normalleştir.
    a = _normalize(sign_a, exponent_a, mantissa_a)
    b = _normalize(sign_b, exponent_b, mantissa_b)

    sign_a = (a >> 7) & 1
    exponent_a = (a >> 4) & 0b111
    mantissa_a = a & 0b1111

    sign_b = (b >> 7) & 1
    exponent_b = (b >> 4) & 0b111
    mantissa_b = b & 0b1111

    # Üsleri eşitlemek için küçük üslü mantissayı sağa kaydır.
    if exponent_a > exponent_b:
        mantissa_b >>= exponent_a - exponent_b
        exponent = exponent_a
    elif exponent_b > exponent_a:
        mantissa_a >>= exponent_b - exponent_a
        exponent = exponent_b
    else:
        exponent = exponent_a

    # İşaretlere göre mantissaları topla veya çıkar.
    signed_a = -mantissa_a if sign_a else mantissa_a
    signed_b = -mantissa_b if sign_b else mantissa_b
    total = signed_a + signed_b

    if total == 0:
        return 0

    result_sign = 1 if total < 0 else 0
    return _normalize(result_sign, exponent, abs(total))