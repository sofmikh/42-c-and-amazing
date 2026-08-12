
# Push Swap

`Push Swap` is a project designed to sort a set of numbers using a limited set of moves on two stacks.

## Compilation
To compile the program, run:
```bash
make
```

This will generate an executable file named `push_swap`.

## Execution
Make sure the binary has execution permissions:
```bash
chmod +x ./push_swap
./push_swap <arguments>
```
For example:
```bash
./push_swap "2 3 1"
```

## Concept
The algorithm uses two stacks, `A` and `B`:
- **Stack A:** Initially holds all the numbers you need to sort.
- **Stack B:** Used for temporary storage during the sorting process.

### Available Moves:
| Move            | Description                                    |
|------------------|------------------------------------------------|
| `sa`            | Swap the top two elements of Stack A.          |
| `sb`            | Swap the top two elements of Stack B.          |
| `pa`            | Push the top element of Stack B to Stack A.    |
| `pb`            | Push the top element of Stack A to Stack B.    |
| `ra`            | Rotate Stack A (first becomes last).           |
| `rb`            | Rotate Stack B (first becomes last).           |
| `rr`            | Rotate both stacks simultaneously.             |
| `rra`           | Reverse rotate Stack A (last becomes first).   |
| `rrb`           | Reverse rotate Stack B (last becomes first).   |
| `rrr`           | Reverse rotate both stacks simultaneously.     |

## Project Structure
- `push_swap.c`: Main program logic.
- `libft/`: Contains auxiliary string and memory functions.
- `Makefile`: Automates the compilation process.

## Testing on Linux
This repository includes a testing script named `push_swap_test_linux.sh`. You can run it as follows:
```bash
./push_swap_test_linux.sh <arguments>
```

> **Note:** Make sure to grant execution permissions to the test script:
```bash
chmod +x push_swap_test_linux.sh
```

## Clean and Rebuild
To clean up and rebuild the project:
```bash
make fclean && make
```
