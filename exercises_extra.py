"""Five additional sample exercises (chapters 6-7 style).

These extend sample_exercises.py to a 10-exercise representative set.
Each function prints exactly the expected output stated in its comment,
mirroring how the tutor site's sandbox compares stdout.
"""


def exercise_6_1():
    # String slicing with a negative step: print "Python" reversed.
    # Expected output: nohtyP
    s = "Python"
    print(s[::-1])


def exercise_6_3():
    # Count word frequencies with a dict; print the count for "ai".
    # Expected output: 3
    words = "ai tutor ai code ai python".split()
    freq = {}
    for w in words:
        freq[w] = freq.get(w, 0) + 1
    print(freq["ai"])


def exercise_7_1():
    # Sum of squares 1..10 with a generator expression.
    # Expected output: 385
    print(sum(i * i for i in range(1, 11)))


def exercise_7_2():
    # Caesar shift: shift uppercase letters forward by 3 (wrap Z->A),
    # leave other characters unchanged. Input text: "ABC123&*XYZ"
    # Expected output: DEF123&*ABC
    text = "ABC123&*XYZ"
    n = 3
    out = []
    for ch in text:
        if "A" <= ch <= "Z":
            out.append(chr((ord(ch) - 65 + n) % 26 + 65))
        else:
            out.append(ch)
    print("".join(out))


def exercise_7_4():
    # Sort (name, score) pairs by score descending, then name ascending;
    # print the top scorer's name. Expected output: Bob
    scores = [("Alice", 88), ("Bob", 95), ("Carol", 95), ("Dave", 70)]
    ranked = sorted(scores, key=lambda p: (-p[1], p[0]))
    print(ranked[0][0])


if __name__ == "__main__":
    exercise_6_1()
    exercise_6_3()
    exercise_7_1()
    exercise_7_2()
    exercise_7_4()
