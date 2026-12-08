def normalize_phone(value):
    """0533 123 45 67, +90 533..., 533... → 905331234567 (ülke koduyla, yalnızca rakam)."""
    d = "".join(c for c in (value or "") if c.isdigit())
    if d.startswith("00"):
        d = d[2:]
    if len(d) == 11 and d.startswith("0"):
        d = "90" + d[1:]
    elif len(d) == 10:
        d = "90" + d
    return d
