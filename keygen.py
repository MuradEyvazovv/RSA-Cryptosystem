import rsa
import stdio
import sys


# Entry point.
def main():
# Accept (lo) int and hi (int) as command-line arguments
    lo = int(sys.argv[1])
    hi = int(sys.argv[2])
# Write the three values in the tuple, separated by a space.
    n, e, d = rsa.keygen(lo, hi)

    stdio.writef("%d %d %d\n", n, e, d)


if __name__ == '__main__':
    main()