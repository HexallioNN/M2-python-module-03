import sys

if __name__ == "__main__":
    items = {}
    count = 0
    for x in sys.argv[1:]:
        temp = x.split(":")
        new_item = {temp[0]: int(temp[1])}
        items.update(new_item)
    print("=== Inventory System Analysis ===")
    total = 0
    for x in items:
        total += items.get(x)
    print(f"Total items in inventory: {total}")
    print(f"Unique item types: {len(items)}")
    print()
    print("=== Current Inventory ===")
    sort = dict(sorted(items.items(), key=lambda item: item[1], reverse=True))
    for x in sort:
        print(f"{x}: {sort[x]} units "
              f"({round(float(sort.get(x) * 100 / total), 1)}%)")
    print()
    print("=== Item Categories ===")
    for x in sort:
        if count == 0:
            print(f"Moderate: {{'{x}': {sort[x]}}}")
            count += 1
        elif count == 1:
            print(f"Scarce: {{'{x}': {sort[x]}, ", end="")
            count += 1
        elif count == len(sort) - 1:
            print(f"'{x}': {sort[x]}}}")
            count += 1
        else:
            print(f"'{x}': {sort[x]}, ", end="")
            count += 1
    print()
    print("=== Management Suggestion ===")
    print("Restock needed: ", end="")
    for x in sort:
        if sort[x] == 1:
            print(f"{x}, ", end="")
    print()
    print()
    print("=== Dictionary Properties Demo ===")
    print("Dictionary keys: ", end="")
    for x in sort:
        print(f"{x}, ", end="")
    print()
    print("Dictionary values: ", end="")
    for x in sort:
        print(f"{sort[x]}, ", end="")
    print()
    try:
        test = items["sword"]
        print("Sample lookup - 'sword' in inventory: True")
    except KeyError:
        print("Sample lookup - 'sword' in inventory: False")
