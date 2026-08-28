import sys


def power_sum(numbers):
    if not numbers:
        return 0

    first = numbers[0]
    remaining = numbers[1:]

    if first <= 0:
        return first ** 4 + power_sum(remaining)

    return power_sum(remaining)


def solve_cases(data, index, remaining_cases, results):
    if remaining_cases == 0:
        return results

    x = int(data[index])

    numbers = list(map(int, data[index + 1].split()))

    if len(numbers) != x:
        results.append("-1")
    else:
        results.append(str(power_sum(numbers)))

    return solve_cases(
        data,
        index + 2,
        remaining_cases - 1,
        results,
    )


def main():
    data = sys.stdin.read().strip().splitlines()

    t = int(data[0])

    answers = solve_cases(data, 1, t, [])

    sys.stdout.write("\n".join(answers))


if __name__ == "__main__":
    main()