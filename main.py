import math
import matplotlib.pyplot as plt

GRAVITY = {
    "earth": 9.81,
    "moon": 1.62,
    "mars": 3.71
}

def degrees_to_radians(angle_deg):
    return angle_deg * (math.pi / 180)

def calculate_trajectory(velocity, angle_deg, planet="earth"):
    planet = planet.lower()
    if velocity <= 0:
        raise ValueError("Initial Velocity must be greater than 0 m/s.")
    if not (0 < angle_deg < 90):
        raise ValueError("Launch Angle must be between 0 and 90 degrees.")
    if planet not in GRAVITY:
        raise ValueError("fUnsupported planet '{planet}'. Choose from: {','.join(GRAVITY.keys())}.")

    theta = degrees_to_radians(angle_deg)
    g = GRAVITY[planet.lower()]

    max_height = ((velocity ** 2 * (math.sin(theta) ** 2)) / (2 * g))
    flight_time = (2 * velocity * math.sin(theta)) / g
    horizontal_range = (velocity ** 2) * math.sin(2 * theta) / g


    return {
        "max_height": round(max_height, 2),
        "flight_time": round(flight_time, 2),
        "horizontal_range": round(horizontal_range, 2),
    }

def get_coordinates(velocity, angle_deg, planet="earth", steps=50):
    traj = calculate_trajectory(velocity, angle_deg, planet)
    flight_time = traj["flight_time"]
    theta = degrees_to_radians(angle_deg)
    dt = flight_time / (steps - 1)
    g = GRAVITY[planet.lower()]

    x_points = []
    y_points = []

    for i in range(steps):
        t = i * dt
        x_points.append(velocity * math.cos(theta) * t)
        y_points.append((velocity * math.sin(theta) * t) - (0.5 * g * (t ** 2)))

    return x_points, y_points

def main():
    while True:
        cmd = input("\nPress Enter to run (or 'q' to quit): ").strip().lower()
        if cmd == "q":
            break

        try:
            velocity = float(input("Enter velocity: "))
            angle_deg = float(input("Enter angle: "))
            planet = input("Enter planet: ").strip() or "earth"

            data = calculate_trajectory(velocity, angle_deg, planet)

            print("\n" + "=" * 35)
            print(f"{'METRIC':<22}  |  {'VALUE':>10}")
            print("-" * 35)
            print(f"{'Max Height (m)':<22}  |  {data['max_height']:>10}")
            print(f"{'Flight Time (s)':<22}  |  {data['flight_time']:>10}")
            print(f"{'Horizontal Range (m)':<22}  |  {data['horizontal_range']:>10}")
            print("=" * 35)

            plot_choice = input("\nPlot trajectory? (y/n): ").strip().lower()
            if plot_choice == "y":
                x_points, y_points = get_coordinates(velocity, angle_deg, planet)
                plt.plot(x_points, y_points)
                plt.title("Trajectory")
                plt.xlabel("horizontal_range")
                plt.ylabel("max_height")
                plt.grid(True)
                plt.show()

        except ValueError as e:
            print(f"Invalid input: {e}")

if __name__ == "__main__":
    main()




