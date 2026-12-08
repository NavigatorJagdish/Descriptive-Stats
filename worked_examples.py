from math import isclose
from statistics import mean, median, multimode, pvariance, pstdev, stdev, variance


def unique_modes(values):
    modes = multimode(values)
    return [] if len(modes) == len(values) else modes


def mean_absolute_deviation(values):
    center = mean(values)
    return mean(abs(value - center) for value in values)


def main():
    muffins = [10, 12, 11, 15, 14, 13, 12]
    marks = [12, 15, 14, 16, 18, 20, 19]
    shoes = [7, 8, 9, 8, 8, 10, 7, 9]
    car_prices = [8000, 9500, 10200, 11000, 50000]
    puzzle_times = [25, 30, 27, 35, 40]
    harvest = [100, 105, 98, 110, 120]
    weights = [50, 52, 53, 54, 51]
    heights = [160, 165, 170, 175]
    electricity = [400, 420, 390, 450, 410]
    points = [15, 18, 20, 22, 25, 17, 19, 21]

    print(f"1. Mean muffin sales: {mean(muffins):.2f} dozen")
    print(f"2. Mean quiz mark: {mean(marks):.2f}")
    print(f"3. Most frequent shoe size: {unique_modes(shoes)[0]}")
    print(f"4. Median car price: {median(car_prices):,}")
    print(f"5. Puzzle time range: {max(puzzle_times) - min(puzzle_times)} minutes")
    print(f"6. Harvest range: {max(harvest) - min(harvest)} kg")
    print(f"7. Mean absolute deviation: {mean_absolute_deviation(weights):.2f} kg")
    print(f"8. Height variance, population/sample: {pvariance(heights):.2f}/{variance(heights):.2f} cm²")
    print(f"   Height standard deviation, population/sample: {pstdev(heights):.2f}/{stdev(heights):.2f} cm")
    print(f"9. Electricity mean: {mean(electricity)} kWh")
    print(f"   Electricity standard deviation, population/sample: {pstdev(electricity):.2f}/{stdev(electricity):.2f} kWh")
    print(f"10. Points mean: {mean(points):.3f}; median: {median(points)}; range: {max(points) - min(points)}")
    print(f"    Mode: {unique_modes(points) or 'none'}; population/sample SD: {pstdev(points):.2f}/{stdev(points):.2f}")
    assert isclose(mean_absolute_deviation(weights), 1.2)
    assert isclose(pvariance(heights), 31.25)
    assert unique_modes(shoes) == [8] and unique_modes(points) == []


if __name__ == "__main__":
    main()
