import datetime
import os

# PART 1: River Station Management
river_stations = {
    'Sungai Klang KL': {'state': 'Selangor', 'wqi': 68.3, 'status': ''},
    'Sungai Muar': {'state': 'Johor', 'wqi': 54.1, 'status': ''},
    'Sungai Pahang': {'state': 'Pahang', 'wqi': 82.5, 'status': ''},
    'Sungai Kinabatangan': {'state': 'Sabah', 'wqi': 94.2, 'status': ''}
}

# Reading log list to store tuples: (timestamp, station_name, wqi)
reading_log = []

def get_classification(wqi):
    """Implement classification logic to convert WQI into a class label and status."""
    if wqi > 92.7:
        return "Class I", "Clean"
    elif wqi > 76.5:
        return "Class II", "Slightly Polluted"
    elif wqi > 51.9:
        return "Class III", "Moderately Polluted"
    elif wqi > 31.0:
        return "Class IV", "Polluted"
    else:
        return "Class V", "Heavily Polluted"

def classify_all_stations():
    """Iterate through stations, update status, and print formatted table."""
    print("\n--- River Station Classifications ---")
    print(f"{'Station Name':<25} | {'State':<15} | {'WQI':<6} | {'Status'}")
    print("-" * 75)
    
    for station, info in river_stations.items():
        cls_label, status_desc = get_classification(info['wqi'])
        info['status'] = f"{cls_label} - {status_desc}"
        print(f"{station:<25} | {info['state']:<15} | {info['wqi']:<6.1f} | {info['status']}")

def add_update_station():
    """Prompt user to add or update a station with input validation."""
    station_name = input("Enter station name: ").strip()
    if not station_name:
        print("Error: Station name cannot be empty.")
        return

    state = input("Enter state: ").strip()
    
    try:
        wqi = float(input("Enter WQI value (0-100): "))
        if not (0 <= wqi <= 100):
            print("Error: WQI value must be between 0 and 100.")
            return
    except ValueError:
        print("Error: Invalid WQI format. Please enter a numeric value.")
        return

    if station_name in river_stations:
        river_stations[station_name]['wqi'] = wqi
        print(f"Station '{station_name}' updated with new WQI: {wqi}")
    else:
        river_stations[station_name] = {'state': state, 'wqi': wqi, 'status': ''}
        print(f"New station '{station_name}' added.")
    
    # Refresh statuses automatically
    for st, info in river_stations.items():
        cls_label, status_desc = get_classification(info['wqi'])
        info['status'] = f"{cls_label} - {status_desc}"

# PART 2: Reading Log and Alert System
def log_reading_and_alerts():
    """Record monitoring readings, validate inputs, and generate alerts."""
    station_name = input("Enter station name to log reading: ").strip()
    
    if station_name not in river_stations:
        print(f"Error: Station '{station_name}' not found.")
        return

    try:
        wqi = float(input("Enter new WQI reading (0-100): "))
        if not (0 <= wqi <= 100):
            print("Error: WQI value must be between 0 and 100.")
            return
    except ValueError:
        print("Error: Invalid WQI format. Please enter a numeric value.")
        return

    # Log entry
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    reading_log.append((timestamp, station_name, wqi))
    river_stations[station_name]['wqi'] = wqi
    
    # Refresh status for the updated station
    cls_label, status_desc = get_classification(wqi)
    river_stations[station_name]['status'] = f"{cls_label} - {status_desc}"
    
    print(f"Success: Logged {wqi} for '{station_name}' at {timestamp}.")

    # Alerts check
    print("\n--- Alerts ---")
    alert_triggered = False
    for st, info in river_stations.items():
        if info['wqi'] <= 51.9:
            print(f"[!] ALERT: {st} in {info['state']} is heavily/polluted (WQI: {info['wqi']}).")
            alert_triggered = True
            
    if not alert_triggered:
        print("All monitored rivers are within acceptable quality levels.")

    # Show log history
    print("\n--- Reading Log History ---")
    if not reading_log:
        print("No readings have been logged yet.")
    else:
        for entry in reading_log:
            print(f"[{entry[0]}] {entry[1]} - WQI: {entry[2]}")

# PART 3: Trend Analysis (Functions & Class)
class RiverStation:
    """Class representing a single monitoring station."""
    def __init__(self, name, state, wqi):
        self.name = name
        self.state = state
        self.wqi = wqi

    def get_class_label(self):
        cls, _ = get_classification(self.wqi)
        return cls

    def print_summary(self):
        print(f"{self.name} | {self.state} | WQI: {self.wqi} | {self.get_class_label()}")

def trend_analysis():
    """Group states by average WQI, detect improvements/declines, count classes."""
    print("\n--- OOP Class Test ---")
    if len(river_stations) >= 2:
        stations_list = list(river_stations.items())
        # Instantiate 2 objects using dictionary data
        obj1 = RiverStation(stations_list[0][0], stations_list[0][1]['state'], stations_list[0][1]['wqi'])
        obj2 = RiverStation(stations_list[1][0], stations_list[1][1]['state'], stations_list[1][1]['wqi'])
        obj1.print_summary()
        obj2.print_summary()

    # Group by state and average WQI
    print("\n--- State Average WQI (Sorted) ---")
    state_totals = {}
    state_counts = {}
    for info in river_stations.values():
        state = info['state']
        state_totals[state] = state_totals.get(state, 0) + info['wqi']
        state_counts[state] = state_counts.get(state, 0) + 1

    averages = []
    for state in state_totals:
        avg = state_totals[state] / state_counts[state]
        averages.append((state, avg))
    
    # Sort descending
    averages.sort(key=lambda x: x[1], reverse=True)
    for state, avg in averages:
        print(f"{state:<15}: {avg:.1f} WQI")

    # Trend detection via reading_log
    print("\n--- Trend Detection ---")
    station_readings = {}
    for timestamp, st_name, wqi in reading_log:
        if st_name not in station_readings:
            station_readings[st_name] = []
        station_readings[st_name].append(wqi)
    
    max_improvement = -999
    worst_decline = 999
    best_station = None
    worst_station = None
    sufficient_data = False

    for st, r_list in station_readings.items():
        if len(r_list) >= 2:
            sufficient_data = True
            diff = max(r_list) - min(r_list)
            # Find the actual sequential trend (last vs first)
            trend = r_list[-1] - r_list[0] 
            
            if trend > max_improvement:
                max_improvement = trend
                best_station = st
            if trend < worst_decline:
                worst_decline = trend
                worst_station = st

    if sufficient_data and best_station:
        print(f"Greatest Improvement: {best_station} (+{max_improvement:.1f} WQI)")
        print(f"Greatest Decline: {worst_station} ({worst_decline:.1f} WQI)")
    else:
        print("Insufficient data for trend analysis. Please log more readings.")

    # Class Counts
    print("\n--- Station Class Summary ---")
    class_counts = {"Class I": 0, "Class II": 0, "Class III": 0, "Class IV": 0, "Class V": 0}
    for info in river_stations.values():
        cls, _ = get_classification(info['wqi'])
        class_counts[cls] += 1
    
    for cls, count in class_counts.items():
        print(f"{cls}: {count} station(s)")

# PART 4: File Handling & Exception
def export_load_report():
    """Save and load the dictionary to/from a text file with robust exception handling."""
    print("\n--- File Operations ---")
    print("1. Export data to file")
    print("2. Load data from file")
    choice = input("Select an option (1-2): ")

    filename = "river_report.txt"

    if choice == '1':
        try:
            with open(filename, 'w') as f:
                for station, info in river_stations.items():
                    # Format: name, state, wqi, status
                    f.write(f"{station},{info['state']},{info['wqi']},{info['status']}\n")
            print(f"Success: Data exported to '{filename}'.")
        except PermissionError:
            print(f"Error: Permission denied to write to '{filename}'.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    elif choice == '2':
        try:
            with open(filename, 'r') as f:
                river_stations.clear()
                for line in f:
                    parts = line.strip().split(',')
                    if len(parts) >= 3:
                        st_name = parts[0].strip()
                        state = parts[1].strip()
                        wqi_val = float(parts[2].strip())
                        
                        river_stations[st_name] = {'state': state, 'wqi': wqi_val, 'status': ''}
            print(f"Success: Data loaded from '{filename}'.")
            
            # Re-run classification to update statuses
            for info in river_stations.values():
                cls_label, status_desc = get_classification(info['wqi'])
                info['status'] = f"{cls_label} - {status_desc}"
                
        except FileNotFoundError:
            print(f"Error: The file '{filename}' does not exist. Try exporting first.")
        except ValueError:
            print("Error: Corrupted file data. A non-numeric WQI value was found.")
        except PermissionError:
            print(f"Error: Permission denied to read '{filename}'.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
    else:
        print("Invalid choice.")

# MAIN MENU LOOP
def main():
    # Make sure initial statuses are populated before user interaction
    for info in river_stations.values():
        cls_label, status_desc = get_classification(info['wqi'])
        info['status'] = f"{cls_label} - {status_desc}"

    while True:
        print("\n======= Main Menu =======")
        print("1. Classify All Stations")
        print("2. Add / Update Station")
        print("3. Log Monitoring Reading    (Part 2)")
        print("4. Trend Analysis            (Part 3)")
        print("5. Export / Load Report      (Part 4)")
        print("0. Exit")
        
        choice = input("Enter choice: ").strip()
        
        if choice == '1':
            classify_all_stations()
        elif choice == '2':
            add_update_station()
        elif choice == '3':
            log_reading_and_alerts()
        elif choice == '4':
            trend_analysis()
        elif choice == '5':
            export_load_report()
        elif choice == '0':
            print("Exiting River Quality Monitoring System. Goodbye!")
            break
        else:
            print("Invalid selection. Please try again.")

if __name__ == "__main__":
    main()