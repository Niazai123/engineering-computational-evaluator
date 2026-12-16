# Engineering & Computational Evaluator

## Physics Toolkit

A Python-based command-line application designed to perform fundamental physics calculations with input validation and numerical error handling.

The project currently provides calculations for average speed, acceleration, kinetic energy, and gravitational potential energy.

This project is developed to practice Python programming, numerical computation, input validation, and basic software development practices through practical physics applications.
## Features

- **Average Speed:** Calculates average speed using distance and time.
- **Acceleration:** Calculates average acceleration using initial velocity, final velocity, and time.
- **Kinetic Energy:** Calculates kinetic energy using mass and velocity.
- **Potential Energy:** Calculates gravitational potential energy using mass, height, and gravitational acceleration.

### Input Validation and Error Handling

- Validates numerical inputs.
- Rejects non-finite values such as `nan` and `inf`.
- Enforces physical input constraints, including non-negative distance, positive mass, and positive time where applicable.
- Handles invalid numerical input and overflow errors.
- Checks calculation results for numerical validity.
## Testing

The project includes automated unit tests using Python's `unittest` framework.

The test suite covers:
- Normal calculation scenarios.
- Invalid input handling.
- Non-finite values (`nan` and `inf`).
- Boundary conditions.
- Numerical overflow.

Run the tests using:

```bash
python -m unittest discover
```

## Physics Formulas

The application uses the following equations:

| Calculation | Formula | SI Unit |
|---|---|---|
| Average Speed | v = d / t | m/s |
| Average Acceleration | a = (v_f - v_i) / t | m/s² |
| Kinetic Energy | KE = ½mv² | Joules (J) |
| Gravitational Potential Energy | PE = mgh | Joules (J) |

Where:

- d = Distance (meters)
- t = Time (seconds)
- v = Velocity (meters per second)
- v_i = Initial velocity (meters per second)
- v_f = Final velocity (meters per second)
- m = Mass (kilograms)
- h = Height relative to a reference level (meters)
- g = Gravitational acceleration (9.81 m/s²)

## Technologies Used

- **Python 3:** Core programming language.
- **Math module:** Used for numerical validation and checking finite values.
- **Command-Line Interface (CLI):** Provides an interactive menu for users.
- **Unittest:** Used for automated testing.
## Project Structure

```text
engineering-computational-evaluator/
├── main.py
├── tests/
│   └── test_main.py
├── README.md
└── .gitignore
```
## How to Run

### Prerequisites

- Python 3.8 or later.

### Steps

1. Clone the repository:

   ```bash
   git clone https://github.com/Niazai123/engineering-computational-evaluator.git
   ```

2. Navigate to the project directory:

   ```bash
   cd engineering-computational-evaluator
   ```

3. Run the application:

   ```bash
   python main.py
   ```

## Example Usage

When the application starts, users are presented with an interactive menu:

```text
==================================
          Physics Toolkit
==================================
1. Calculate Average Speed
2. Calculate Acceleration
3. Calculate Kinetic Energy
4. Calculate Potential Energy
5. Exit
```

Example calculation:

```text
Enter your choice (1-5): 1
You selected Average speed.
Enter distance in meters: 100
Enter time in seconds: 20

Average speed: 5.00 m/s
```

## Future Improvements

- Add more physics and engineering calculations.
- Introduce NumPy for scientific computation.
- Add visualization using Matplotlib.
- Improve the command-line interface.
- Expand numerical methods and computational capabilities.
- Introduce modular code organization as the project grows.
