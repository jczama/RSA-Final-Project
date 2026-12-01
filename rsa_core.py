import random
from rsa_prereqs import get_prime, ee_alg, fast_mod_exp
from rsa_output import output_keygen


def key_gen(size: int) -> ((int, int), (int, int)):
    p = get_prime(size // 2)
    q = get_prime(size // 2)
    n = p * q
    ttnt = (p - 1) * (q - 1)

    e = random.randint(3, p - 2)
    while ee_alg(e, ttnt)[0] != 1:
        e = random.randint(3, p - 2)

    d = ee_alg(e, ttnt)[1]  # modular inverse of e mod ttnt

    output_keygen(p, q, n, ttnt, e, d)
    return (n, e), (n, d)


def encrypt(message: int, key: (int, int)) -> int:
    # Keys are stored as (n, exponent), so the exponent is key[1] and the modulus is key[0]
    return fast_mod_exp(message, key[1], key[0])
