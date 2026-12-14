def recursive(day, days):
    if day > days:
        return
    print(f"Day {day}")
    day += 1
    recursive(day, days)


def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))
    recursive(1, days)
    print("Harvest time!")
