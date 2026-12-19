'''
['меч', 'утка']
True
10 15
'''

def clone_inventory(items: list[str]) -> list[str]:
    return items.copy()
bag = ["меч"]
copy = clone_inventory(bag)
copy.append("утка")
assert bag == ["меч"]
assert copy == ["меч", "утка"]
assert copy is not bag
