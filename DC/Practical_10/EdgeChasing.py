wait = [
    [0, 1, 0],  
    [0, 0, 1],  
    [1, 0, 0],  
]


def chase(start, current, seen):
    for nxt in range(3):
        if wait[current][nxt] == 1:
            print(f"Probe: P{start} -> P{current} -> P{nxt}")

            if nxt == start:
                return True

            if not seen[nxt]:
                seen[nxt] = True
                if chase(start, nxt, seen):
                    return True
    return False


if __name__ == "__main__":
    seen = [False] * 3
    seen[0] = True

    if chase(0, 0, seen):
        print("Deadlock detected: cycle found")
    else:
        print("No deadlock detected")