import random
import math
import matplotlib.pyplot as plt
# Fixed Random Seed
random.seed(42)

# Generate Interarrival Time: Generate the time until the next customer arrives
def generate_interarrival_time(lamda_rate):
    return random.expovariate(lamda_rate)

# Generate Service Time: Generate how long the customer will take in service
def generate_service_time(mu):
    return random.expovariate(mu)

# Process Arrival Event: Check if customer gets service, waits in queue, or is dropped
def process_arrival(current_time,servers,queue,departure_times,queue_capacity,mu,dropped_customers):
    free_server = -1 #not empty servers
    # Search for free server
    for i in range(len(servers)):
        if servers[i] == False: # false means empty
            free_server = i
            break
    # CASE 1: Free server exists
    if free_server != -1:
        servers[free_server] = True
        service_time = generate_service_time(mu)
        departure_times[free_server] = ( current_time + service_time )
    # CASE 2: Queue has space
    elif len(queue) < queue_capacity:
        queue.append(current_time)
    # CASE 3: Queue is full
    else:
        dropped_customers += 1
    return (servers,  queue,  departure_times,  dropped_customers )

# Process Departure Event: Process customer departure and serve next waiting customer
def process_departure(current_time,server_index,servers,queue,departure_times,mu,
                      total_waiting_time,served_customers):
    # Customer finished service
    served_customers += 1
    # Queue not empty
    if len(queue) > 0:
        arrival_time = queue.pop(0)
        waiting_time = (current_time - arrival_time)
        total_waiting_time += waiting_time
        service_time = generate_service_time(mu)
        departure_times[server_index] = (current_time + service_time )
    # Queue empty
    else:
        servers[server_index] = False
        departure_times[server_index] = math.inf
    return (servers,queue,departure_times,total_waiting_time,served_customers)

# Find Next Event
def find_next_event(next_arrival_time,departure_times):
    earliest_departure = min(departure_times)
    # Arrival event first
    if next_arrival_time < earliest_departure:
        return ("arrival",next_arrival_time, None)
    # Departure event first
    else:
        server_index = departure_times.index(earliest_departure  )
        return ( "departure", earliest_departure, server_index  )
    
# Print Results
def print_results(total_arrivals,served_customers,dropped_customers,average_waiting_time,average_queue_length
    ,utilization,dropping_probability):
    print("\n===== Simulation Results =====")
    print(f"Total Arrivals: {total_arrivals}")
    print(f"Served Customers: {served_customers}")
    print(f"Dropped Customers: {dropped_customers}")
    print(f"Average Waiting Time: "
          f"{average_waiting_time:.4f}")
    print(f"Average Queue Length: "
          f"{average_queue_length:.4f}")
    print(f"System Utilization: "
          f"{utilization:.4f}")
    print(f"Dropping Probability: "
          f"{dropping_probability:.4f}")


# Main Simulation Function
def simulate_bank(c,lamda_rate,mu,queue_capacity,max_arrivals,show_results=True):
    # System Variables
    current_time = 0
    servers = [False] * c
    departure_times = [math.inf] * c
    queue = []
    # Statistics
    total_waiting_time = 0
    dropped_customers = 0
    served_customers = 0
    total_arrivals = 0
    area_under_queue = 0
    busy_time = 0
    last_event_time = 0
    # First Arrival
    next_arrival_time = (generate_interarrival_time(lamda_rate))
    # Simulation Loop
    while (
    total_arrivals < max_arrivals
        or any(servers)
        or len(queue) > 0
    ):
        # Stop generating arrivals
        if total_arrivals >= max_arrivals:
            next_arrival_time = math.inf
        (
      # comapre current arrival and current departure and choose the min of them
            event_type,
            event_time,
            server_index
        ) = find_next_event(
            next_arrival_time,
            departure_times
        )
        current_time = event_time
        # Update Statistics as event changed
        time_since_last_event = (
            current_time - last_event_time
        )
        area_under_queue += (
            len(queue) * time_since_last_event
        )
        busy_servers = servers.count(True)
        busy_time += (
            busy_servers * time_since_last_event
        )
        last_event_time = current_time
        # ARRIVAL EVENT
        if event_type == "arrival":
            total_arrivals += 1
            (
                servers,
                queue,
                departure_times,
                dropped_customers
            ) = process_arrival(
                current_time,
                servers,
                queue,
                departure_times,
                queue_capacity,
                mu,
                dropped_customers
            )
            next_arrival_time = (
                current_time +
                generate_interarrival_time(
                    lamda_rate
                )
            )
        # DEPARTURE EVENT
        else:
            (
                servers,
                queue,
                departure_times,
                total_waiting_time,
                served_customers
            ) = process_departure(
                current_time,
                server_index,
                servers,
                queue,
                departure_times,
                mu,
                total_waiting_time,
                served_customers
            )
    # Final Calculations
    if served_customers > 0:
        average_waiting_time = (
            total_waiting_time / served_customers
        )
    else:
        average_waiting_time = 0
    dropping_probability = (
        dropped_customers / total_arrivals
    )
    average_queue_length = (
        area_under_queue / current_time
    )
    utilization = (
        busy_time / (c * current_time)
    )
    # Print Results
    if show_results:
        print_results(total_arrivals,served_customers,dropped_customers,average_waiting_time,average_queue_length,
                      utilization,dropping_probability)
    return (average_waiting_time,average_queue_length,utilization,dropping_probability )

# Basic Simulation(task 1,task 2)
def run_basic_simulation():
    c = int(input("Enter number of servers: "))
    lamda_rate = float(
        input("Enter arrival rate (lamda): ")
    )
    mu = float(
        input("Enter service rate (mu): ")
    )
    queue_capacity = int(
        input("Enter queue capacity: ")
    )
    max_arrivals = int(
        input("Enter number of customers: ")
    )
    simulate_bank(
        c,
        lamda_rate,
        mu,
        queue_capacity,
        max_arrivals
    )

# Find Minimum Number of Servers: to reduce waiting time to half
def find_minimum_servers():
    original_servers = int(
        input("Enter original number of servers: ") )
    lamda_rate = float(
        input("Enter arrival rate (lamda): "))
    mu = float(
        input("Enter service rate (mu): "))
    queue_capacity = int(
        input("Enter queue capacity: "))
    max_arrivals = int(
        input("Enter number of customers: "))
    print("\n=================================")
    print("Running Original System")
    print("=================================\n")
    (
        original_waiting_time,
        original_queue_length,
        original_utilization,
        original_dropping
    ) = simulate_bank(
        original_servers,
        lamda_rate,
        mu,
        queue_capacity,
        max_arrivals
    )
    # Target Waiting Time
    target_waiting_time = (
        original_waiting_time / 2
    )
    print(f"\nTarget Waiting Time = "
          f"{target_waiting_time:.4f}")
    # Start Search From Higher Number
    servers = original_servers + 1
    # Search Loop
    while True:
        print(f"\nTesting with {servers} servers...\n")
        (
            waiting_time,
            queue_length,
            utilization,
            dropping
        ) = simulate_bank(
            servers,
            lamda_rate,
            mu,
            queue_capacity,
            max_arrivals
        )
        if waiting_time <= target_waiting_time:
            break
        servers += 1
    # Improvement Percentage
    improvement = (
        (
            original_waiting_time -
            waiting_time
        )
        /
        original_waiting_time
    ) * 100
    # Final Comparison
    print("\n=================================")
    print("FINAL COMPARISON")
    print("=================================\n")
    print(f"Original Servers: "
          f"{original_servers}")
    print(f"New Servers Required: "
          f"{servers}")
    print("\n---------- BEFORE ----------")
    print(f"Waiting Time: "
          f"{original_waiting_time:.4f}")
    print(f"Queue Length: "
          f"{original_queue_length:.4f}")
    print(f"Utilization: "
          f"{original_utilization:.4f}")
    print(f"Dropping Probability: "
          f"{original_dropping:.4f}")
    print("\n---------- AFTER ----------")
    print(f"Waiting Time: "
          f"{waiting_time:.4f}")
    print(f"Queue Length: "
          f"{queue_length:.4f}")
    print(f"Utilization: "
          f"{utilization:.4f}")
    print(f"Dropping Probability: "
          f"{dropping:.4f}")
    print("\n=================================")
    print(f"Waiting Time Improvement: "
          f"{improvement:.2f}%")
    print("=================================")

# Plot Graphs Function
def plot_graphs(x_values, waiting_times, queue_lengths, utilizations, dropping_probabilities, parameter_name):
    # Graph 1
    plt.figure(figsize=(7, 5))
    plt.plot(x_values,waiting_times,marker='o' )
    plt.xlabel(parameter_name)
    plt.ylabel("Average Waiting Time")
    plt.title( f"{parameter_name} vs Waiting Time" )
    plt.grid(True)
    plt.show()
    # Graph 2
    plt.figure(figsize=(7, 5))
    plt.plot( x_values, queue_lengths, marker='o' )
    plt.xlabel(parameter_name)
    plt.ylabel("Average Queue Length")
    plt.title(f"{parameter_name} vs Queue Length")
    plt.grid(True)
    plt.show()
    # Graph 3
    plt.figure(figsize=(7, 5))
    plt.plot( x_values,utilizations, marker='o')
    plt.xlabel(parameter_name)
    plt.ylabel("System Utilization")
    plt.title(f"{parameter_name} vs Utilization" )
    plt.grid(True)
    plt.show()
    # Graph 4
    plt.figure(figsize=(7, 5))
    plt.plot(x_values, dropping_probabilities,marker='o')
    plt.xlabel(parameter_name)
    plt.ylabel("Dropping Probability")
    plt.title(f"{parameter_name} vs Dropping Probability" )
    plt.grid(True)
    plt.show()
    # Graph 5
    plt.figure(figsize=(9, 6))
    plt.plot(x_values,waiting_times,marker='o',label='Waiting Time')
    plt.plot(x_values,queue_lengths,marker='s',label='Queue Length')
    plt.plot(x_values,utilizations,marker='^',label='Utilization')
    plt.plot(x_values,dropping_probabilities,marker='d',label='Dropping Probability')
    plt.xlabel(parameter_name)
    plt.ylabel("Performance Metrics")
    plt.title(f"{parameter_name} vs All Performance Metrics")
    plt.legend()
    plt.grid(True)
    plt.show()

# Sensitivity Analysis(task 5)
def sensitivity_analysis():
    c = int(input("Enter number of servers: " ))
    lamda_rate = float(input("Enter base lamda value: "))
    mu = float(input("Enter base mu value: "))
    queue_capacity = int(input("Enter base queue capacity: "))
    max_arrivals = int(input("Enter number of customers: "))
    print("\n===== Sensitivity Analysis =====")
    print("1. Lamda Analysis")
    print("2. Mu Analysis")
    print("3. Queue Capacity Analysis")
    print("4. Run All")
    choice = input("\nEnter your choice: ")
    # Lamda Analysis
    if choice == "1" or choice == "4":
        lamda_values = [10, 15, 20, 25, 30, 35]
        waiting_times = []
        queue_lengths = []
        utilizations = []
        dropping_probabilities = []
        for value in lamda_values:
            ( waiting, queue_length, utilization, dropping
            ) = simulate_bank( c, value, mu, queue_capacity, max_arrivals, False)
            waiting_times.append(waiting)
            queue_lengths.append(queue_length)
            utilizations.append(utilization)
            dropping_probabilities.append(dropping)
        plot_graphs(lamda_values,waiting_times,queue_lengths,utilizations,dropping_probabilities,"Lamda")
    # Mu Analysis
    if choice == "2" or choice == "4":
        mu_values = [3, 4, 5, 6, 7, 8]
        waiting_times = []
        queue_lengths = []
        utilizations = []
        dropping_probabilities = []
        for value in mu_values:
            (waiting,queue_length,utilization,dropping
            ) = simulate_bank(c,lamda_rate,value,queue_capacity,max_arrivals,False
            )
            waiting_times.append(waiting)
            queue_lengths.append(queue_length)
            utilizations.append(utilization)
            dropping_probabilities.append(dropping)
        plot_graphs(mu_values,waiting_times,queue_lengths,utilizations,dropping_probabilities,"Mu")
    # Queue Capacity Analysis
    if choice == "3" or choice == "4":
        k_values = [2, 4, 6, 8, 10, 12, 15]
        waiting_times = []
        queue_lengths = []
        utilizations = []
        dropping_probabilities = []
        for value in k_values:
            (waiting,queue_length,utilization,dropping
            ) = simulate_bank(c,lamda_rate,mu,value,max_arrivals,False)
            waiting_times.append(waiting)
            queue_lengths.append(queue_length)
            utilizations.append(utilization)
            dropping_probabilities.append( dropping)
        plot_graphs(k_values,waiting_times,queue_lengths,utilizations,dropping_probabilities,"Queue Capacity (K)")

# Main Menu
def main_menu():
    print("\n===== BANK QUEUE SIMULATION =====")
    print("1. Basic Simulation & Performance Metrics (Task 1 & 2)")
    print("2. Find Minimum Number of Servers (Task 4)")
    print("3. Sensitivity Analysis & Graphs (Task 5)")
    choice = input("\nEnter your choice: ")
    if choice == "1":
        run_basic_simulation()
    elif choice == "2":
        find_minimum_servers()
    elif choice == "3":
        sensitivity_analysis()
    else:
        print("Invalid choice")
main_menu()