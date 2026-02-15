from NumericalMethods import GaussSeidel

def main():
    # System 1:
    # [ 3 -1  1 |  2]
    # [ 1  4  1 | 12]
    # [ 2  1  2 | 10]
    Aaug1 = [
        [3.0, -1.0, 1.0, 2.0],
        [1.0,  4.0, 1.0, 12.0],
        [2.0,  1.0, 2.0, 10.0]
    ]
    x0_1 = [0.0, 0.0, 0.0]
    x1 = GaussSeidel(Aaug1, x0_1, Niter=15)
    print("System 1 solution (after 15 iters):")
    for i, val in enumerate(x1):
        print(f"x{i + 1} = {val:0.6f}")

    # System 2:
    # [ 1 10  2  4 |  2]
    # [ 3  1  4 12 | 12]
    # [ 9  2  3  4 | 21]
    # [ 1  2  7  3 | 37]
    Aaug2 = [
        [1.0, 10.0, 2.0, 4.0, 2.0],
        [3.0,  1.0, 4.0, 12.0, 12.0],
        [9.0,  2.0, 3.0, 4.0, 21.0],
        [1.0,  2.0, 7.0, 3.0, 37.0]
    ]
    x0_2 = [0.0, 0.0, 0.0, 0.0]
    x2 = GaussSeidel(Aaug2, x0_2, Niter=15)
    print("\nSystem 2 solution (after 15 iters):")
    for i, val in enumerate(x2):
        print(f"x{i + 1} = {val:0.6f}")


if __name__ == "__main__":
    main()
