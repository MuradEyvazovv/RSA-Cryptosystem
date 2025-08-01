import rsa
import stdio
import sys


# Entry point. # This code accept 2 integers as commnad line arguments
def main():
    n = int(sys.argv[1])
    d = int(sys.argv[2])
# This code will compute number in bits per character
    width = rsa.bitLength(n)
# Accept the encrypted message (in binary) from standard output
    message = stdio.readAll()
# Вecrypt message, width number of bits at each iterations
    for i in range(0, len(message) - 1, width):
        s = message[i:i + width]
        y = rsa.bin2dec(s)
        x = rsa.decrypt(y, n, d)
        stdio.write(chr(x))


if __name__ == '__main__':
    main()