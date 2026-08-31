Bank Multi-Server Queueing System Simulation

Overview

A discrete-event simulation of a multi-server bank queueing system with limited waiting capacity. Customers arrive randomly, join a First-Come, First-Served (FCFS) queue, and are served by available customer service representatives.

The project combines queueing theory, probability, simulation, and 3D visualization to analyze and optimize bank operations.

Features

* Exponential distribution for customer interarrival times
* Exponential distribution for service times
* Discrete-event handling:
  * Customer Arrival
  * Service Start
  * Service Completion
  
* FCFS queue management with limited capacity
* Simulation of 10,000+ customer arrivals

* Performance analysis:
  * Expected waiting time
  * Expected queue length
  * Server utilization
  * Customer dropping probability
    
* Optimization of the minimum number of service representatives required to reduce waiting time by approximately 50%
* Sensitivity analysis by changing arrival rate (λ), service rate (μ), or queue capacity (K)

3D Bank Simulation

A complementary 3D bank simulation was developed using AnyLogic to visualize customer movement, queue formation, service interactions, and overall flow through the bank.

Technologies
* Python
* AnyLogic
* Discrete-Event Simulation
* Queueing Theory
* Probability & Statistics

Results
The simulation was used to evaluate system performance under different configurations and identify how staffing levels and system parameters affect waiting time, queue length, server utilization, and customer dropping probability.

Project Structure
Bank-Queue-Simulation/
│
├── simulation.py
├── results/
├── README.md
└── AnyLogic-3D-Model/

