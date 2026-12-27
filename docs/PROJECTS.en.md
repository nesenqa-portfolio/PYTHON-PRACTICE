# Technical project notes

[Back to the portfolio](../README.en.md) · [Versión en español](PROJECTS.md)

The examples below are based on a source-code review. They are not results from automated tests or an independent runtime verification.

## 1. Numerical computing and data manipulation

| Program | Implementation | Potential improvement |
|---|---|---|
| Calculator | Accepts two numbers and an operator, performs the operation and rounds to three decimal places. | Handle division by zero and nonnumeric input. |
| Mass converter | Converts kilograms to pounds and vice versa using a factor of 2.20462. | Reject invalid units or quantities and separate conversion logic from the interface. |
| Temperature converter | Implements Celsius/Fahrenheit conversions with two decimal places. | Add Kelvin and check the physical range. |
| Email parser | Splits an address at the `@` character to obtain its username and domain. | Handle missing delimiters and malformed inputs. |
| Compound interest | Validates positive principal, nonnegative rate and positive time; applies annual compounding. | Support other compounding frequencies and handle nonnumeric input. |
| Countdown timer | Decomposes seconds into days, hours, minutes and seconds; waits one second per iteration. | Handle negative inputs and measure elapsed time to reduce drift. |

**Example inputs:**

- Calculator: `+`, `7` and `5` produce `12.0`.
- Mass conversion: `1` kg is approximately `2.2` lb.
- Temperature: `0` °C equals `32.0` °F.
- Compound interest: 1000 monetary units at 5% for two years yield 1102.50 with annual compounding.

## 2. Interactive applications

### Shopping list

[Source code](../Python/Project_7_mercado_list/list.py)

Records items, prices and quantities. Uses parallel lists and `zip` to calculate subtotals and the accumulated amount.

A natural next step would be to replace parallel lists with a structure that keeps each item's data together, use decimal arithmetic to avoid monetary rounding issues, and validate inputs.

### Physics quiz

[Source code](../Python/Project_8_preguntados/quiz.py)

A five-question interactive exercise about work, energy and forces. It stores responses, compares them with a defined answer key, and calculates the percentage score.

A next step could separate question data from game logic, validate answer choices and check the scientific content before using the quiz for formal assessment.

### Point-of-sale prototype

[Source code](../Python/Project_9_menu_for_larah/concession_program.py)

A dictionary-based menu supports price lookup, adding items to a shopping cart, and displaying an order summary. This is an early exercise in command-line checkout logic, not a production sales management system.

Potential extensions: item quantities, removing items, transaction persistence, decimal arithmetic and validation.

## 3. Games and algorithms

| Program | Implementation | Potential improvement |
|---|---|---|
| [Number guessing](../Python/Project_10_numguesser/guessing_numeros.py) | Generates a number from 1 to 1000, provides hints and counts attempts. | Distinguish out-of-range attempts and add configurable difficulty. |
| [Rock-paper-scissors](../Python/Project_11_piedra_papel_tijera/yankenpo.py) | Plays against a randomly selected option and allows replay. | Record outcomes and compute win, loss and draw frequencies. |
| [Dice simulator](../Python/Project_12_boardgame_time/monopoly.py) | Rolls a chosen number of dice; displays faces side-by-side and sums their values. | Validate the dice count and explore the distribution over many rolls. |
| [Character substitution](../Python/Project_13_secrets/secrets.py) | Shuffles a character alphabet, replaces characters, and reverses the transformation with the same in-session key. | Use sample text only; handle unsupported characters and separate the two operations. |

**Security note:** the substitution exercise does not provide cryptographic security. It uses a conventional pseudorandom generator, prints plaintext, and does not persist the key. Do not use it for passwords, personal data or real secrets.

## 4. Next steps

- Separate calculation and application logic from input/output to make testing easier.
- Validate inputs and handle predictable errors.
- Add unit tests for deterministic calculations.
- Keep functions and data structures simple and descriptive.
- Document design decisions and results as the projects evolve.

These are opportunities for improvement, not features already implemented. The original code retains its individual style and personality.
