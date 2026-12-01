import random
from rsa_core import key_gen, encrypt
from rsa_output import dig_sig_output, dig_cert_output, authentication_output
import hashlib


def dig_sig(message: str, priv_key: (int, int)) -> str:
    msg_hash = hashlib.sha256(bytes(message, "utf-8")).digest()
    hash_int = int.from_bytes(msg_hash, "big")
    signature = encrypt(hash_int, priv_key)
    dig_sig_output(message, msg_hash, hash_int, str(signature))
    return str(signature)


def dig_cert(name: str, public_key: (int, int), signing_key: (int, int)) -> str:
    message = name + " " + str(public_key)
    signature = dig_sig(message, signing_key)
    dig_cert_output(message, signing_key, signature)
    return message + " " + signature


def authentication(name: str, pub_key: (int, int), priv_key: (int, int), signing_key: (int, int),
                   verification_key: (int, int)) -> bool:
    certificate = dig_cert(name, pub_key, signing_key)
    verification_num = random.randint(2, pub_key[0] - 1)
    encrypted_num = encrypt(verification_num, priv_key)
    decrypted_num = encrypt(encrypted_num, pub_key)
    authentication_output(name, pub_key, priv_key, signing_key, verification_key,
                          certificate, verification_num, encrypted_num, decrypted_num)
    # Authentication succeeds when Bob recovers the agreed-upon number
    return verification_num == decrypted_num
