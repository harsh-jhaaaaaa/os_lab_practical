# Concise Project Report

## Title
OS Resource Management Simulator using Python and Bash

## Objective
To build an integrated application that simulates CPU scheduling, memory management, deadlock avoidance and disk scheduling, then reports measurable performance results.

## Design
A menu-driven Python application loads one common JSON dataset and calls reusable modules. Bash scripts provide launching and automated test execution. Results are written to CSV, a chart is generated, and activity is logged.

## Algorithms
CPU: FCFS, SJF, Priority, Round Robin.
Memory: FIFO and LRU.
Deadlock: Banker's Algorithm.
Storage: FCFS, SSTF, SCAN.

## Metrics
CPU: average waiting time and average turnaround time.
Memory: page faults.
Disk: total head movement.
Deadlock: safe/unsafe state and safe sequence.

## Testing
Automated unit tests cover normal CPU, memory, deadlock and disk cases plus invalid parameter handling.

## Conclusion
The project demonstrates how operating systems allocate CPU time, manage memory, avoid unsafe resource allocation and optimize disk access, while providing comparable analytical output through one integrated workflow.
