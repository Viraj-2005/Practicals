reply = [True, True, True]


def request(id):
    print(f"P{id} requests critical section")
    for i in range(len(reply)):
        if i != id:
            print(f"P{i} replies OK")
    return True


if __name__ == "__main__":
    p = 1
    if request(p):
        print(f"P{p} enters critical section")
        print(f"P{p} exits critical section")