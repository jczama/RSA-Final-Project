import random


def fast_mod_exp(base: int, power: int, modulus: int) -> int:
    result = 1
    while power > 0:
        if power % 2 == 1:
            result = result * base
            result = result % modulus
        power = power // 2
        base = base * base
        base = base % modulus
    return result


def mr_test(number: int, base: int) -> bool:
    s = 0
    t = number - 1
    while t % 2 == 0 and t > 0:
        t = t // 2
        s = s + 1

    if fast_mod_exp(base, t, number) == 1:
        return True

    for i in range(0, s):
        if fast_mod_exp(base, t * (2 ** i), number) == number - 1:
            return True

    return False


def get_prime(size: int) -> int:
    passed = False
    prime = 0
    while passed is False:
        passed = True
        # Random number exactly `size` bits long (top bit always set)
        prime = random.randrange(2 ** (size - 1), 2 ** size)
        bases = random.sample(range(2, 1001), 10)
        for base in bases:
            if mr_test(prime, base) is False:
                passed = False
                break
    return prime


def ee_alg(a: int, b: int) -> (int, int, int):
    q_prev, r_prev, s_prev, t_prev = None, a, 1, 0
    q_curr, r_curr, s_curr, t_curr = a // b, b, 0, 1

    while r_curr > 1:
        r_curr, r_prev = r_prev % r_curr, r_curr
        if r_curr == 0:
            # GCD is greater than 1, so no modular inverse exists
            return r_prev, None, None
        q_curr, q_prev = r_prev // r_curr, q_curr
        s_curr, s_prev = s_prev - s_curr * q_prev, s_curr
        t_curr, t_prev = t_prev - t_curr * q_prev, t_curr

    return r_curr, s_curr % b, t_curr % a


def mod_inv(num: int, modulus: int) -> int:
    return ee_alg(num, modulus)[1]
