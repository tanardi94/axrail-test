import os
import sys
import json
from solver import Solver

def read_json(file_path):
    with open(file_path, 'r') as file:
        return json.load(file)

def handle_json_data(data, file_name):
    """Handle different JSON formats (single test case or array of test cases)"""
    if isinstance(data, list):
        # Multiple test cases
        print(f"\nFound {len(data)} test cases in {file_name}")
        print("Choose a test case:")
        
        for i, case in enumerate(data, 1):
            case_name = case.get('name', f'Case {i}')
            print(f"{i}. {case_name}")
        
        while True:
            try:
                choice = int(input(f"\nChoose test case (1-{len(data)}): "))
                if 1 <= choice <= len(data):
                    selected_case = data[choice - 1]
                    print(f"\nSelected: {selected_case.get('name', f'Case {choice}')}")
                    return selected_case
                else:
                    print(f"Please enter a number between 1 and {len(data)}!")
            except ValueError:
                print("Please enter a valid number!")
    else:
        # Single test case
        return data

def get_manual_input():
    """Get input manually from user"""
    print("=== Manual Input Mode ===")
    
    # Get number of flights
    while True:
        try:
            n_cities = int(input("Enter number of cities: "))
            if n_cities <= 0:
                print("Number of cities must be positive!")
                continue
            break
        except ValueError:
            print("Please enter a valid integer!")

    while True:
        try:
            n_flights = int(input("Enter number of flights: "))
            if n_flights < 0:
                print("Number of flights cannot be negative!")
                continue
            break
        except ValueError:
            print("Please enter a valid integer!")
    
    # Get flights data
    flights = []
    print(f"\nEnter {n_flights} flights in format: from_city to_city price")
    print("Example: 0 1 100")

    for i in range(n_flights):
        while True:
            try:
                flight_input = input(f"Flight {i+1}: ").strip().split()
                if len(flight_input) != 3:
                    print("Please enter exactly 3 values: from_city to_city price")
                    continue
                
                from_city = int(flight_input[0])
                to_city = int(flight_input[1])
                price = int(flight_input[2])
                
                if price < 0:
                    print("Price cannot be negative!")
                    continue
                
                flights.append([from_city, to_city, price])
                break
            except ValueError:
                print("Please enter valid integers!")
    
    # Get source city
    while True:
        try:
            source = int(input("\nEnter source city: "))
            if source >= n_cities:
                print(f"Source city must be less than {n_cities}!")
                continue
            break
        except ValueError:
            print("Please enter a valid integer!")
    
    # Get destination city
    while True:
        try:
            destination = int(input("Enter destination city: "))
            if destination >= n_cities:
                print(f"Destination city must be less than {n_cities}!")
                continue
            break
        except ValueError:
            print("Please enter a valid integer!")
    
    # Get max stops
    while True:
        try:
            max_stops = int(input("Enter maximum number of stops: "))
            if max_stops < 0:
                print("Maximum stops cannot be negative!")
                continue
            break
        except ValueError:
            print("Please enter a valid integer!")
    
    return {
        'flights': flights,
        'source': source,
        'destination': destination,
        'max_stops': max_stops,
        'cities': n_cities,
        'flights_count': n_flights
    }

def display_input_data(data):
    """Display the input data for confirmation"""
    print("\n" + "="*50)
    print("INPUT DATA SUMMARY")
    print("="*50)
    
    if 'name' in data:
        print(f"Test Case: {data['name']}")
    
    print(f"Source: {data['source']}")
    print(f"Destination: {data['destination']}")
    print(f"Maximum stops: {data['max_stops']}")
    
    if 'expected' in data:
        expected_text = "No path exists" if data['expected'] == -1 else str(data['expected'])
        print(f"Expected result: {expected_text}")
    
    print("\nFlights:")
    for i, flight in enumerate(data['flights']):
        print(f"  {i+1}. From {flight[0]} to {flight[1]}, Cost: {flight[2]}")
    print("="*50)

def get_json_files():
    """Get list of JSON files in data directory"""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(current_dir, '..', 'tests')
    
    if not os.path.exists(data_dir):
        return []
    
    json_files = []
    for file in os.listdir(data_dir):
        if file.endswith('.json'):
            json_files.append(file)
    
    return sorted(json_files)

def choose_json_file():
    """Let user choose which JSON file to use"""
    json_files = get_json_files()
    
    if not json_files:
        print("❌ No JSON files found in data directory!")
        return None
    
    print("\nAvailable JSON files:")
    for i, file in enumerate(json_files, 1):
        print(f"{i}. {file}")
    
    while True:
        try:
            choice = int(input(f"\nChoose file (1-{len(json_files)}): "))
            if 1 <= choice <= len(json_files):
                return json_files[choice - 1]
            else:
                print(f"Please enter a number between 1 and {len(json_files)}!")
        except ValueError:
            print("Please enter a valid number!")

def choose_input_method():
    """Let user choose input method"""
    print("Cheapest Flights Within K Stops - Solution")
    print("="*45)
    print("Choose input method:")
    print("1. Read from JSON file")
    print("2. Manual input")
    print("3. Exit")
    
    while True:
        try:
            choice = int(input("\nEnter your choice (1-3): "))
            if choice in [1, 2, 3]:
                return choice
            else:
                print("Please enter 1, 2, or 3!")
        except ValueError:
            print("Please enter a valid number!")

def main():
    while True:
        choice = choose_input_method()
        
        if choice == 3:
            print("Goodbye!")
            break
        
        try:
            solver = Solver()
            
            if choice == 1:
                # JSON file input
                selected_file = choose_json_file()
                if selected_file is None:
                    continue
                
                current_dir = os.path.dirname(os.path.abspath(__file__))
                data_file = os.path.join(current_dir, '..', 'tests', selected_file)

                print(f"\nReading from: {selected_file}")
                raw_data = read_json(data_file)
                input_data = handle_json_data(raw_data, selected_file)
                
            elif choice == 2:
                # Manual input
                input_data = get_manual_input()
            
            # Display input data
            display_input_data(input_data)
            
            # Extract data
            flights = input_data['flights']
            source = input_data['source']
            destination = input_data['destination']
            max_stops = input_data['max_stops']

            # For manual input, use n_cities directly; for JSON, infer if not present
            if 'cities' in input_data:
                n_cities = input_data['cities']
            else:
                all_nodes = []
                for f in flights:
                    if len(f) >= 2:
                        all_nodes.extend([f[0], f[1]])
                all_nodes.extend([source, destination])
                n_cities = max(all_nodes) + 1 if all_nodes else 1

            # Solve the problem
            print("\nSolving...")
            result = solver.findCheapestPrice(n_cities, flights, source, destination, max_stops)
            
            # Display result
            print("\n" + "="*50)
            print("RESULT")
            print("="*50)
            
            if result == -1:
                print("❌ No available flights within the given stops. Therefore the cost is: -1")
            else:
                print(f"✅ The cheapest flight cost is: {result}")
            
            # Validate against expected result if available
            if 'expected' in input_data:
                expected = input_data['expected']
                if result == expected:
                    print(f"✅ CORRECT! Result matches expected value: {expected}")
                else:
                    expected_text = "No path exists" if expected == -1 else str(expected)
                    print(f"❌ INCORRECT! Expected: {expected_text}, Got: {result}")
            
            print("="*50)
            
            # Ask if user wants to continue
            while True:
                continue_choice = input("\nDo you want to solve another case? (y/n): ").lower().strip()
                if continue_choice in ['y', 'yes']:
                    print()
                    break
                elif continue_choice in ['n', 'no']:
                    print("Goodbye!")
                    return
                else:
                    print("Please enter 'y' or 'n'!")
                    
        except FileNotFoundError:
            print(f"❌ Error: Input file not found!")
            print("Please ensure the input.json file exists in the data directory.")
            print("File should be located at: ../data/input.json")
            
        except KeyError as e:
            print(f"❌ Error: Missing required field in JSON: {e}")
            print("Required fields: flights, source, destination, max_stops")
            
        except json.JSONDecodeError:
            print("❌ Error: Invalid JSON format in input file!")
            
        except ImportError:
            print("❌ Error: flight_solver.py not found!")
            print("Please ensure flight_solver.py exists in the same directory.")
            
        except Exception as e:
            print(f"❌ Unexpected error: {e}")

if __name__ == "__main__":
    main()