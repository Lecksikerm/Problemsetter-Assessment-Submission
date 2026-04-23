import random


def gen_case(n: int, q: int, seed: int = 0) -> str:
    random.seed(seed)
    h = [random.randint(1, 10**9) for _ in range(n)]
    lines = [f"{n} {q}", " ".join(map(str, h))]
    for _ in range(q):
        l = random.randint(1, n)
        r = random.randint(l, n)
        lines.append(f"{l} {r}")
    return "\n".join(lines)


if __name__ == "__main__":
    print(gen_case(n=20, q=20, seed=42))
