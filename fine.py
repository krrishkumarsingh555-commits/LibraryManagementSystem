def fine(days):
    total = 0
    rate = 10

    while days > 0:
        if days >= 7:
            total += 7 * rate
            days -= 7
            rate = rate * 2
        else:
            total += days * rate
            break

    return total
