import math


def calculate_garden_plan(area_sq_ft, cost_per_ft, coverage_per_can):
    # Radius of a circle from area: Area = pi * r^2  =>  r = sqrt(Area / pi)
    radius = math.sqrt(area_sq_ft / math.pi)

    # Circumference (boundary length): C = 2 * pi * r
    circumference = 2 * math.pi * radius

    # Whole units needed using math.ceil()
    fencing_ft_needed = math.ceil(circumference)
    paint_cans_needed = math.ceil(area_sq_ft / coverage_per_can)
    estimated_fencing_cost = fencing_ft_needed * cost_per_ft

    return {
        "radius": radius,
        "circumference": circumference,
        "fencing_ft_needed": fencing_ft_needed,
        "paint_cans_needed": paint_cans_needed,
        "estimated_fencing_cost": estimated_fencing_cost,
    }


def main():
    area = 150          # sq. ft.
    fence_rate = 120    # Rs. per ft
    paint_coverage = 40 # sq. ft. per can

    plan = calculate_garden_plan(area, fence_rate, paint_coverage)

    print("=== Circular Garden Project Plan ===")
    print(f"Garden Area      : {area} sq. ft.")
    print(f"Calculated Radius: {plan['radius']:.2f} ft")
    print(f"Exact Perimeter  : {plan['circumference']:.2f} ft")
    print(f"Fence to Buy     : {plan['fencing_ft_needed']} ft (rounded up)")
    print(f"Paint Cans Needed: {plan['paint_cans_needed']} cans (rounded up)")
    print(f"Est. Fence Cost  : Rs. {plan['estimated_fencing_cost']}")


if __name__ == "__main__":
    main()