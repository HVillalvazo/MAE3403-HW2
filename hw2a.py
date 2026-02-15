from NumericalMethods import GPDF, Probability

def main():
    # 1) P(x < 105 | N(100, 12.5))
    mu1 = 100.0
    sig1 = 12.5
    c1 = 105.0
    p1 = Probability(GPDF, (mu1, sig1), c1, GT=False)

    # 2) P(x > mu + 2sigma | N(100, 3))
    mu2 = 100.0
    sig2 = 3.0
    c2 = mu2 + 2.0 * sig2  # 106
    p2 = Probability(GPDF, (mu2, sig2), c2, GT=True)

    print(f"P(x<{c1:0.2f}|N({mu1:0.0f},{sig1:0.1f}))={p1:0.2f}")
    print(f"P(x>{c2:0.2f}|N({mu2:0.0f},{sig2:0.0f}))={p2:0.2f}")

if __name__ == "__main__":
    main()
