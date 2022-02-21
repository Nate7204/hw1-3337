#!/usr/bin/env python3
import json
from base64 import b64decode
import sys
import traceback
import Crypto.Cipher as cc
from Crypto.Cipher import AES
# BEGIN SOLUTION
# please import only standard modules and make sure that your code compiles and runs without unhandled exceptions 
# END SOLUTION


def problem_1():
    with open("cipher1.bin", "rb") as cipher_file:
        cipher_text = cipher_file.read()

    # BEGIN SOLUTION
    key = bytes([1,2] * 8)
    iv = bytes([0] * 16)
    c = AES.new(key, AES.MODE_CBC, iv)
    plain_text = c.decrypt(cipher_text)
    # END SOLUTION

    with open("plain1.txt", "wb") as plain_file:
        plain_file.write(plain_text)


def problem_2():
    with open("cipher2.bin", "rb") as cipher_file:
        cipher_text = cipher_file.read()
    # BEGIN SOLUTION
    key = bytes([1,2] * 8)
    iv = bytes([0] * 16)
    n = 16
    chunks = [cipher_text[i:i+n] for i in range(0, len(cipher_text), n)]
    chunks[0], chunks[1] = chunks[1], chunks[0]
    final_cipher = chunks[0] + chunks[1] + chunks[2]
    c = AES.new(key, AES.MODE_CBC, iv)
    plain_text = c.decrypt(final_cipher)

    with open("plain2.txt", "wb") as plain_file:
        plain_file.write(plain_text)


def problem_3():
    with open("cipher3.bmp", "rb") as cipher_file:
        cipher_bmp = cipher_file.read()
    with open("msg3.bmp", "rb") as message_file:
        other_bmp = message_file.read()
    # BEGIN SOLUTION
    modified_cipher = other_bmp[:1000] + cipher_bmp[1000:]
    # END SOLUTION

    with open("cipher3_modified.bmp", "wb") as modified_cipher_file:
        modified_cipher_file.write(modified_cipher)


def problem_4():
    with open("plain4A.txt", "rb") as plain_file:
        plain_text_a = plain_file.read()
    with open("cipher4A.bin", "rb") as cipher_file:
        cipher_text_a = cipher_file.read()
    with open("cipher4B.bin", "rb") as cipher_file:
        cipher_text_b = cipher_file.read()
    # BEGIN SOLUTION
    # citing https://nitratine.net/blog/post/xor-python-byte-strings/ for help on this
    key = bytes([_a ^ _b for _a, _b in zip(cipher_text_a, plain_text_a)])
    plain_text = bytes([_a ^ _b for _a, _b in zip(cipher_text_b, key)])
    # END SOLUTION

    with open("plain4B.txt", "wb") as plain_file:
        plain_file.write(plain_text)


def problem_5():
    with open("cipher5.bin", "rb") as cipher_file:
        cipher_text = cipher_file.read()

    # BEGIN SOLUTION
    #plain_text = bytearray()
    #iv = bytes([0] * 16)
    #for m in range(10):
    #    for d in range(10):
    #        for y in range(10):
    #           key = bytes([m] + [d] + [y] + [0] * 13)
    #           c = AES.new(key, AES.MODE_CBC, iv)
    #           dec = c.decrypt(cipher_text)
    #           byte_list = [dec[i:i+1] for i in range(len(dec))]
    #           res = all(int.from_bytes(ele, "big") >= 0 and int.from_bytes(ele, "big") < 128 for ele in byte_list) 
    #            if res:
    #                plain_text = dec
    #            #print(c.decrypt(cipher_text))
    # END SOLUTION

    with open("plain5.txt", "wb") as plain_file:
        plain_file.write(plain_text)


def main():
    try:
        problem_1()
        problem_2()
        problem_3()
        problem_4()
        problem_5()
    except Exception:
        print("Exception:")
        traceback.print_exc(file=sys.stdout)


if __name__ == "__main__":
    main()
