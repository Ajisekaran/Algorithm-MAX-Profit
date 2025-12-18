from __future__ import annotations


BUILDINGS = {
	"T": {"duration": 5, "rate": 1500},
	"P": {"duration": 4, "rate": 1000},
	"C": {"duration": 10, "rate": 2000},
}

BUILD_ORDER = sorted(
	BUILDINGS.items(),
	key=lambda item: item[1]["duration"] / item[1]["rate"],
)


def _earnings_for_counts(time_unit: int, counts: dict[str, int]) -> int:
	base_time = 0
	total = 0

	for label, props in BUILD_ORDER:
		count = counts[label]
		if count == 0:
			continue

		duration = props["duration"]
		rate = props["rate"]

		operational_sum = count * (time_unit - base_time) - duration * count * (count + 1) // 2
		if operational_sum <= 0:
			
			if base_time + duration * count > time_unit:
				return -1
			operational_sum = 0

		total += rate * operational_sum
		base_time += duration * count

	return total


def solve_max_profit(time_unit: int) -> tuple[int, list[str]]:
	if time_unit < 0:
		raise ValueError("time_unit must be non-negative")

	max_earnings = -1
	solutions: list[str] = []

	max_c = time_unit // BUILDINGS["C"]["duration"]
	for c in range(max_c + 1):
		time_after_c = time_unit - c * BUILDINGS["C"]["duration"]
		max_t = time_after_c // BUILDINGS["T"]["duration"]
		for t in range(max_t + 1):
			time_after_t = time_after_c - t * BUILDINGS["T"]["duration"]
			max_p = time_after_t // BUILDINGS["P"]["duration"]
			for p in range(max_p + 1):
				total_build_time = (
					c * BUILDINGS["C"]["duration"]
					+ t * BUILDINGS["T"]["duration"]
					+ p * BUILDINGS["P"]["duration"]
				)
				if total_build_time > time_unit:
					continue

				counts = {"T": t, "P": p, "C": c}
				earnings = _earnings_for_counts(time_unit, counts)
				if earnings < 0:
					continue

				if earnings > max_earnings:
					max_earnings = earnings
					solutions = [f"T: {t} P: {p} C: {c}"]
				elif earnings == max_earnings:
					solutions.append(f"T: {t} P: {p} C: {c}")

	if max_earnings < 0:
		max_earnings = 0
		solutions = ["T: 0 P: 0 C: 0"]

	return max_earnings, solutions


def _print_results(time_unit: int, earnings: int, solutions: list[str]) -> None:
	print(f"Time Unit: {time_unit}")
	print(f"Earnings: ${earnings}")
	print("Solutions:")
	for entry in solutions:
		print(entry)
	print("-" * 20)


if __name__ == "__main__":
	import sys

	if len(sys.argv) > 1:
		for value in sys.argv[1:]:
			n = int(value)
			earn, sols = solve_max_profit(n)
			_print_results(n, earn, sols)
	else:
		test_inputs = [7, 8, 13, 49]
		for n in test_inputs:
			earn, sols = solve_max_profit(n)
			_print_results(n, earn, sols)
