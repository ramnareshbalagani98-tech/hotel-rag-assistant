def print_hotels(hotels):
    for h in hotels:
        print("-" * 40)
        for k, v in h.items():
            print(f"{k}: {v}")
