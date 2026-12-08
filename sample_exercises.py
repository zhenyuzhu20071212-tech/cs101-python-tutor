"""Sample exercises from the CS101 Python Tutor exercise bank.

Each exercise ships with test cases; the site runs the learner's code
in an in-browser Python sandbox and compares stdout with the expected
output. These five are representative of the 19 auto-graded exercises.
"""


def exercise_1_1():
    # Print the result of 512 GB expressed in GiB, rounded to 2 decimals.
    # Expected output: 476.84
    print(round(512 * 1000**3 / 1024**3, 2))


def exercise_2_3():
    # Given the list below, print elements at indices 1..3 (left-closed,
    # right-open slicing).
    # Expected output: [20, 30, 40]
    nums = [10, 20, 30, 40, 50]
    print(nums[1:4])


def exercise_3_2():
    # The shallow-copy trap: [[0]*3]*3 shares one inner list.
    # Build a 3x3 grid the safe way and set grid[0][0] = 1.
    # Expected output: [[1, 0, 0], [0, 0, 0], [0, 0, 0]]
    grid = [[0] * 3 for _ in range(3)]
    grid[0][0] = 1
    print(grid)


def exercise_4_1():
    # Count how many integers from 1 to 100 are divisible by 3 or 5.
    # Expected output: 47
    count = 0
    for i in range(1, 101):
        if i % 3 == 0 or i % 5 == 0:
            count += 1
    print(count)


def exercise_5_2():
    # Recursive function: f(1) = 10, f(x) = f(x-1) + 2.
    # Print f(3). Expected output: 14
    def f(x):
        if x == 1:
            return 10
        return f(x - 1) + 2

    print(f(3))


if __name__ == "__main__":
    exercise_1_1()
    exercise_2_3()
    exercise_3_2()
    exercise_4_1()
    exercise_5_2()
