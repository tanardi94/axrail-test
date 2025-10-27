
# Cheapest Flights Within K Stops

This project provides a solution to find the cheapest flight price from one city to another with a maximum of K stops (transits). Input can be provided via a JSON file or manually through the terminal.

## Project Structure

```
src/
	main.py           # Main interactive program, supports manual or JSON input
	solver.py         # Algorithm for finding the cheapest price
	json_reader.py 	  # Utility for reading JSON files
tests/
	*.json            # Collection of test cases in JSON format
README.md             # Documentation
```

## Running the Program

Run the application with:

```
python src/main.py
```

The program will prompt for input:
- Choose input from a JSON file (in the `tests/` folder) or manual input
- If you choose a file, a list of available JSON files will be shown
- Manual input: enter the number of cities, number of flights, flight data, source, destination, and max stops

## JSON Input Format

Example JSON file format:

```
{
	"flights": [[0,1,100],[1,2,100],[0,2,500]],
	"source": 0,
	"destination": 2,
	"max_stops": 1,
	"expected": 200
	"cities": 3
}
```

## Testing

Test cases are available as JSON files in the `tests/` folder. To run a test manually, start the program and select the desired test case file.

Automated unit tests are not yet available.

## Notes
- The main algorithm is in `src/solver.py` (class `Solver`).
- The JSON reader utility is in `src/json_reader.py`.

---
Feel free to contribute or modify as needed.