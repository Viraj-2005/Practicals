import sys
from xmlrpc.client import ServerProxy

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print(f"Usage: {sys.argv[0]} host a b")
        sys.exit(1)

    host = sys.argv[1]
    a = int(sys.argv[2])
    b = int(sys.argv[3])

    proxy = ServerProxy(f"http://{host}:8000/")
    result = proxy.minimum(a, b)
    print(f"Minimum = {result}")