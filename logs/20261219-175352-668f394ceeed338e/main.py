n = int(input())
guests = [input().strip() for _ in range(n)]
idx = guests.index("Nemo")
name1 = guests[(idx - 1) % n]
name2 = guests[(idx + 1) % n]
print(f"{name1} and {name2}")