import rsa
import stdio
import sys


# Entry point.
def main():
# Accept n(int) and e (integer)...
    n = int(sys.argv[1])
    e = int(sys.argv[2])
# Compute number of bits
    width = rsa.bitLength(n)
# Accept the message to encrypt from standard
    message = stdio.readAll()
# Encrypt each character in message and write standard output
    for c in message:
        x = ord(c)
        y = rsa.encrypt(x, n, e)
        stdio.write(rsa.dec2bin(y, width))

    stdio.writeln()


if __name__ == '__main__':
    main()