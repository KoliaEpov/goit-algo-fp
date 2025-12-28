import random
import matplotlib.pyplot as plt


def first_cube():
    return random.randint(1, 6)


def second_cube():
    return random.randint(1, 6)


def sum_of_cubes():
    return first_cube() + second_cube()


def run_experiment(count):
    data = {i: {"count": 0, "prob": 0} for i in range(2, 13)}
    while count:
        data[sum_of_cubes()]["count"] += 1
        count -= 1

    return data


def calculate_probability(data, count):
    for i in data:
        data[i]["prob"] = data[i]["count"] / count

    return data


def main():
    count = 900
    first_result = run_experiment(count)

    first_exp_result = calculate_probability(first_result, count)
    print('first_exp_result', first_exp_result)
    sums = list(first_exp_result.keys())
    probs = [first_exp_result[s]["prob"] for s in sums]
    plt.figure()
    plt.bar(sums, probs)
    plt.xlabel("Sum of two dice")
    plt.ylabel("Probability")
    plt.title("Dice Sum Probability")
    plt.show()


if __name__ == "__main__":
    main()
