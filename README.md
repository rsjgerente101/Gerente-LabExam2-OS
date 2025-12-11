# 2nd Lab Examination – Operating Systems  
### NAME: Risa Joy F. Gerente  
### Course: CS19L (4412)
--

# **1. bankers_algo.py**

## Program Overview
This program implements the Banker’s Algorithm, a classic deadlock-avoidance method used by operating systems to determine whether a resource-allocation state is safe or unsafe. The program evaluates predefined matrices and computes whether all processes can run to completion without causing a deadlock.

This file includes:
- Allocation Matrix  
- Maximum Demand Matrix  
- Available Resources  
- Computed Need Matrix  
- Safety Algorithm  
- Final determination of system state  

All values are already provided inside the program, so **no user input is required**.

---

## Internal Data Used
The program uses five processes and four resource types. It computes:

1. **Need Matrix**  
   *Need = Maximum Demand – Current Allocation*

2. **Safety Sequence**  
   The algorithm simulates allocating resources to each process to analyze whether all processes can finish in some order.
---

## Program Output
When executed, the program automatically displays:

- Number of processes and resources  
- All matrices (Allocation, Max Demand, Need)  
- Available resources  
- A step-by-step simulation of the safety check  
- Final result stating:
  - **SAFE STATE** + the safe sequence  
  - or **UNSAFE STATE** if no safe sequence exists  

---

# **2. cpu_scheduling.py**

## Program Overview
This program simulates two CPU scheduling algorithms:

1. **First-Come, First-Served (FCFS)**  
   - Non-preemptive  
   - Processes are executed based on arrival order  

2. **Preemptive Shortest Job First (SJF / SRTF)**  
   - Preemptive scheduling  
   - CPU always selects the process with the shortest remaining burst time  

---

## User Input Requirements
Upon running the program, the user is asked to enter:

- Number of processes  
- Arrival time for each process  
- Burst time for each process  

The program then performs calculations for:
- Completion Time (CT)  
- Turnaround Time (TAT = CT – AT)  
- Waiting Time (WT = TAT – BT)  

Both algorithms produce a **Gantt Chart** showing the timeline of CPU execution.

---

## rogram Output Summary

### **For FCFS**
- Displays the ordered execution based on arrival time.  
- The Gantt chart shows continuous execution of each process.  
- Computes and prints:
  - CT, TAT, WT for each process  
  - Average TAT and WT  

### **For Preemptive SJF**
- Simulates process switching at every time unit.  
- Generates a Gantt chart with merged consecutive segments for readability.  
- Computes and prints:
  - CT, TAT, WT for each process  
  - Statistics for average TAT and WT  

---

# How to Run the Programs

## **Prerequisites**
- Python 3.x must be installed.  
- No additional libraries or packages are required.

---

## **Running the Banker's Algorithm**

1. Open a terminal (Command Prompt, PowerShell, or VS Code terminal).  
2. Navigate to the folder where the file is located: cd path/to/LABEXAM2-OS
3. Run the program: python bankers_algo.py (This will immediately display all matrices and the safety state result.)

## **Running the CPU Scheduling Simulator**

1. Open a terminal and navigate to the folder:cd path/to/LABEXAM2-OS
2. Run the program:
python cpu_scheduling.py
3. Follow the on-screen prompts:
- Enter number of processes  
- Provide arrival and burst times  

The program will then display:
- Gantt chart  
- Completion, turnaround, and waiting times  
- Overall averages  

---
### Example output: FCFS SCHEDULING
 CPU Scheduling Simulator
--------------------------------
[1] FCFS Scheduling
[2] Preemptive SJF Scheduling
[0] Exit Program
--------------------------------
Enter your choice (1, 2, or 0): 1
Enter number of processes: 4
Enter Arrival Time and Burst Time for each process:
  Arrival time for P1: 3
  Burst time for P1: 10
  Arrival time for P2: 1
  Burst time for P2: 3
  Arrival time for P3: 4
  Burst time for P3: 1
  Arrival time for P4: 3
  Burst time for P4: 4

FCFS Scheduling Results

Gantt Chart:
| IDLE | P2 | P1 | P4 | P3 |
 0    1    4   14   18   19

PID     AT      BT      CT      TAT     WT
P2      1       3       4       3       0
P1      3       10      14      11      1
P4      3       4       18      15      11
P3      4       1       19      15      14

Average Turnaround Time: 11.00
Average Waiting Time   : 6.50

### Example output: Preemptive SJF Scheduling
--------------------------------
 CPU Scheduling Simulator
--------------------------------
[1] FCFS Scheduling
[2] Preemptive SJF Scheduling
[0] Exit Program
--------------------------------
Enter your choice (1, 2, or 0):

[1] FCFS Scheduling
[1] FCFS Scheduling
[2] Preemptive SJF Scheduling
[0] Exit Program
--------------------------------
Enter your choice (1, 2, or 0): 2
Enter number of processes: 10
Enter Arrival Time and Burst Time for each process:
  Arrival time for P1: 20
  Burst time for P1: 10
  Arrival time for P2: 3
  Burst time for P2: 2
  Arrival time for P3: 1
  Burst time for P3: 5
  Arrival time for P4: 12
  Burst time for P4: 4
  Arrival time for P5: 2
  Burst time for P5: 6
  Arrival time for P6: 1
  Burst time for P6: 3
  Arrival time for P7: 5
  Burst time for P7: 
Burst time must be an integer.
  Burst time for P7: 5
  Arrival time for P8: 5
  Burst time for P8: 1
  Arrival time for P9: 4
  Burst time for P9: 5
  Arrival time for P10: 1
  Burst time for P10: 6

Preemptive SJF Scheduling Results

Gantt Chart:
| P6 | P2 | P8 | P3 | P4 | P9 | P7 | P10 | P5 | P1 |
 1    4    6    7   12   16   21   26   32   38   48

PID     AT      BT      CT      TAT     WT
P3      1       5       12      11      6
P6      1       3       4       3       0
P10     1       6       32      31      25
P5      2       6       38      36      30
P2      3       2       6       3       1
P9      4       5       21      17      12
P7      5       5       26      21      16
P8      5       1       7       2       1
P4      12      4       16      4       0
P1      20      10      48      28      18

Average Turnaround Time: 15.60
Average Waiting Time   : 10.90


--------------------------------
 CPU Scheduling Simulator
--------------------------------
[1] FCFS Scheduling
[2] Preemptive SJF Scheduling
[0] Exit Program
--------------------------------

### Example output: BANKER'S ALGORITHM
python bankers_algo.py

Banker's Algorithm
No. of Processes: 5
No. of Resources: 4

Current Allocation Matrix:
P0: [1, 0, 2, 1]
P1: [2, 1, 0, 0]
P2: [3, 1, 2, 1]
P3: [0, 2, 1, 1]
P4: [1, 1, 0, 2]

Maximum Demand Matrix:
P0: [3, 2, 2, 1]
P1: [4, 3, 1, 2]
P2: [3, 3, 3, 4]
P3: [1, 3, 2, 3]
P4: [2, 2, 1, 3]

Need Matrix:
P0: [2, 2, 0, 0]
P1: [2, 2, 1, 2]
P2: [0, 2, 1, 3]
P3: [1, 1, 1, 2]
P4: [1, 1, 1, 1]

Available Resources: [3, 2, 2, 1]

System is in a SAFE STATE.
Safe sequence: P0 -> P1 -> P3 -> P2 -> P4

