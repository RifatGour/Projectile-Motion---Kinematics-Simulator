# Projectile Motion & Kinematics Simulator

A Python-based command-line simulator that calculates and visualizes the trajectory of a launched object under different planetary gravitational conditions.

The simulator uses basic kinematics equations to calculate maximum height, flight time, and horizontal range. It supports Earth, Moon, and Mars and provides an optional trajectory plot using Matplotlib.

## Features

- **Planetary Gravity:** Simulates projectile motion under the gravitational acceleration of Earth, Moon, and Mars.
- **Angle Conversion:** Converts launch angles from degrees to radians using Python's `math` module.
- **Trajectory Calculations:** Calculates maximum height, total flight time, and horizontal range.
- **Input Validation:** Handles invalid velocity, launch angles, and planet names using `ValueError`.
- **Coordinate Generation:** Generates evenly spaced X and Y coordinates throughout the projectile's flight.
- **Interactive CLI:** Accepts user input for velocity, launch angle, and planetary selection.
- **Visualization:** Optionally plots the projectile's trajectory using Matplotlib.

## Technologies Used

- Python 3
- Math module
- Matplotlib

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/YOUR-USERNAME/projectile-motion-simulator.git
   ```

2. Navigate to the project directory:

   ```bash
   cd projectile-motion-simulator
   ```

3. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the simulator from your terminal:

```bash
python main.py
```

Enter the following information when prompted:

- Initial velocity (m/s)
- Launch angle (degrees)
- Planet name (Earth, Moon, or Mars)

The program displays a formatted summary of the calculated results and provides an option to visualize the trajectory.

## Physics & Mathematical Formulas

The simulator uses the following projectile motion equations:

**1. Maximum Height**

H = (v² × sin²(θ)) / (2g)

**2. Total Flight Time**

T = (2 × v × sin(θ)) / g

**3. Horizontal Range**

R = (v² × sin(2θ)) / g

Where:

- `v` = Initial velocity (m/s)
- `θ` = Launch angle
- `g` = Gravitational acceleration (m/s²)

### Planetary Gravity Constants

| Planet | Gravity (m/s²) |
|---|---:|
| Earth | 9.81 |
| Moon | 1.62 |
| Mars | 3.71 |

## Example Verification

For an initial velocity of 20 m/s and a launch angle of 45°:

**Earth:**
- Maximum Height: 10.19 m
- Flight Time: 2.88 s
- Horizontal Range: 40.77 m

The same launch conditions on the Moon produce a significantly greater horizontal range due to its lower gravitational acceleration.

## Input Validation

The simulator checks that:

- Initial velocity is greater than zero.
- Launch angle is between 0° and 90° (exclusive).
- The selected planet exists in the supported gravity dictionary.

Invalid inputs raise a `ValueError`.

## Project Structure

```text
projectile-motion-simulator/
│
├── main.py
├── requirements.txt
└── README.md
```

## Future Improvements

- Add support for more planets.
- Introduce air resistance.
- Allow users to compare trajectories across multiple planets.
- Add more interactive visualization options.

## What I Learned

Through this project, I gained practical experience in:

- Applying mathematical and physics concepts, particularly projectile motion and kinematics, through Python programming.
- Working with Python functions and dictionaries to organize calculations and planetary gravity constants.
- Implementing input validation and handling invalid inputs using `ValueError`.
- Using trigonometric functions and angle conversion with Python's `math` module.
- Generating coordinate points to represent an object's trajectory over time.
- Using Matplotlib to visualize mathematical calculations through graphs.
- Understanding how different gravitational accelerations affect an object's maximum height, flight time, and horizontal range.

## License

This project is open-source and available under the MIT License.