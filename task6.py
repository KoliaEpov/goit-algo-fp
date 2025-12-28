def greedy_algorithm(items, budget):
    sorted_products = sorted(
        items.items(),
        key=lambda x: x[1]['calories'] / x[1]['cost'],
        reverse=True)

    result = []
    total_calories = 0
    remaining_budget = budget

    for name, product in sorted_products:
        if remaining_budget >= product['cost']:
            result.append(name)
            total_calories += product['calories']
            remaining_budget -= product['cost']

    return {
        'items': result,
        'total_calories': total_calories,
        'remaining_budget': remaining_budget
        }


def dynamic_programming(items, budget):
    names = list(items.keys())
    costs = [items[name]['cost'] for name in names]
    calories = [items[name]['calories'] for name in names]
    names_len = len(names)

    dp = [[0 for _ in range(budget + 1)] for _ in range(names_len + 1)]

    for i in range(1, names_len + 1):
        for j in range(budget + 1):
            if costs[i-1] <= j:
                dp[i][j] = max(dp[i-1][j], dp[i-1][j - costs[i-1]] + calories[i-1])
            else:
                dp[i][j] = dp[i-1][j]

    selected_items = []
    remaining_budget = budget
    for i in range(names_len, 0, -1):
        if dp[i][remaining_budget] != dp[i-1][remaining_budget]:
            selected_items.append(names[i-1])
            remaining_budget -= costs[i-1]

    return {
        'items': selected_items,
        'total_calories': dp[names_len][budget],
        'remaining_budget': remaining_budget
        }


def main():
    items = {
        'pizza': {'cost': 50, 'calories': 300},
        'hamburger': {'cost': 40, 'calories': 250},
        'hot-dog': {'cost': 30, 'calories': 200},
        'pepsi': {'cost': 10, 'calories': 100},
        'cola': {'cost': 15, 'calories': 220},
        'potato': {'cost': 25, 'calories': 350}
    }
    budget = 100
    print(greedy_algorithm(items, budget))
    print(dynamic_programming(items, budget))


if __name__ == "__main__":
    main()
