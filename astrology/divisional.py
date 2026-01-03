MOVABLE = {0,3,6,9}
FIXED   = {1,4,7,10}

def divisional(longitude, n):
    sign = int(longitude // 30)
    deg = longitude % 30
    amsa = 30 / n
    idx = int(deg // amsa)

    if n == 1:
        return sign, deg

    if sign in MOVABLE:
        start = sign
    elif sign in FIXED:
        start = (sign + 8) % 12
    else:
        start = (sign + 4) % 12

    dsign = (start + idx) % 12
    ddeg = (deg - idx*amsa)/amsa * 30
    return dsign, ddeg
