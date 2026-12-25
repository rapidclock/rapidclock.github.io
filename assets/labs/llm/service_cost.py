from math import ceil


def replay(arrivals: list[int], reviews: set[int]) -> tuple[int, int]:
    device, fallback = 0, 0
    times = []
    for i, arrival in enumerate(arrivals):
        device = max(arrival, device) + 3
        finish = device
        if i in reviews:
            fallback = max(device, fallback) + 80
            finish = fallback
        times.append(finish - arrival)
    times.sort()
    return times[ceil(0.95 * len(times)) - 1], times[-1]


def break_even(review_rate: float, volume: int):
    saving = 0.004 - 0.001 - review_rate * 0.02
    if saving <= 0:
        return None
    monthly = volume * saving - 50
    return round(monthly, 2), round(600 / monthly, 2) if monthly > 0 else None


if __name__ == "__main__":
    arrivals = [i * 10 for i in range(300)]
    for reviews in (set(range(0, 294, 14)), set(range(21))):
        assert len(reviews) == 21
        print(replay(arrivals, reviews))
    for rate in (0.07, 0.12, 0.18):
        print(rate, break_even(rate, 100000))
