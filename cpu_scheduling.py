from typing import List, Tuple


# ===============================================================
#  PROCESS CLASS
#  This class represents a single process in the CPU scheduler.
#  It stores all the important details we need to track such as
#  arrival time, burst time, and completion time.
# ===============================================================
class Process:

    def __init__(self, processid: str, arrivaltime: int, bursttime: int):
        self.processid = processid              # Name/label of the process (ex: P1, P2)
        self.arrivaltime = arrivaltime          # Time the process first appears in the system
        self.bursttime = bursttime              # Total CPU time needed to finish
        self.remainingtime = bursttime          # Remaining time (used for preemptive SJF)
        self.completiontime = 0                 # Time when the process finally completes

    def __repr__(self):
        return (f"Process(pid={self.processid}, AT={self.arrivaltime}, "
                f"BT={self.bursttime}, RT={self.remainingtime}, CT={self.completiontime})")


# ===============================================================
#  PRINT GANTT CHART
#  This function prints a simple Gantt chart to show how the CPU
#  executed processes over time. Each block represents which
#  process was running at a specific time interval.
# ===============================================================
def print_gantt_chart(gantt: List[Tuple[str, int, int]]) -> None:
    if not gantt:
        print("\nNo Gantt chart to display.\n")
        return

    print("\nGantt Chart:")

    # Print each process block
    chart_line = ""
    for pid, start, end in gantt:
        chart_line += f"| {pid} "
    chart_line += "|"
    print(chart_line)

    # Print the timeline below the blocks
    time_line = ""
    for i, (pid, start, end) in enumerate(gantt):
        if i == 0:
            time_line += f"{start:>2}   {end:>2}"
        else:
            time_line += f"   {end:>2}"

    print(time_line)
    print()


# ===============================================================
#  FIRST-COME FIRST-SERVED (FCFS)
#  This is the simplest scheduling method:
#  whoever arrives first gets the CPU first, with no interruptions.
# ===============================================================
def fcfs_scheduling(processes: List[Process]) -> None:
    # Sort based only on arrival time
    procs = sorted(processes, key=lambda p: p.arrivaltime)

    time = 0
    gantt = []

    for p in procs:

        # If no process has arrived yet, CPU stays idle
        if time < p.arrivaltime:
            gantt.append(("IDLE", time, p.arrivaltime))
            time = p.arrivaltime

        # CPU executes the whole burst time in one go (non-preemptive)
        start = time
        end = start + p.bursttime
        time = end

        p.completiontime = end
        gantt.append((p.processid, start, end))

    # Calculate turnaround time and waiting time for each process
    n = len(procs)
    total_wt = 0
    total_tat = 0

    print("\nFCFS Scheduling Results")
    print_gantt_chart(gantt)
    print("PID\tAT\tBT\tCT\tTAT\tWT")

    for p in procs:
        tat = p.completiontime - p.arrivaltime      # Total time from arrival to finish
        wt = tat - p.bursttime                      # Time spent waiting in the ready queue

        total_tat += tat
        total_wt += wt

        print(f"{p.processid}\t{p.arrivaltime}\t{p.bursttime}\t{p.completiontime}\t{tat}\t{wt}")

    print(f"\nAverage Turnaround Time: {total_tat / n:.2f}")
    print(f"Average Waiting Time   : {total_wt / n:.2f}\n")


# ===============================================================
#  PREEMPTIVE SHORTEST JOB FIRST (SJF)
#  Also known as Shortest Remaining Time First.
#  At every time unit, the CPU chooses the process with the least
#  remaining time. This allows interruptions (preemption).
# ===============================================================
def preemptive_sjf_scheduling(processes: List[Process]) -> None:

    # Organize processes by arrival time
    processes = sorted(processes, key=lambda p: p.arrivaltime)
    n = len(processes)

    time = min(p.arrivaltime for p in processes)   # Start at the earliest arrival
    completed = 0
    gantt: List[Tuple[str, int, int]] = []
    last_pid = None                                # Used so we can merge continuous blocks

    while completed < n:

        # Get all processes that have already arrived and still have time left
        ready = [p for p in processes if p.arrivaltime <= time and p.remainingtime > 0]

        # If no process is ready yet, CPU stays idle until the next arrival
        if not ready:
            next_arrival = min(p.arrivaltime for p in processes if p.remainingtime > 0)

            if last_pid != "IDLE":
                gantt.append(("IDLE", time, next_arrival))
                last_pid = "IDLE"

            time = next_arrival
            continue

        # Choose the process with the smallest remaining time
        current = min(ready, key=lambda p: (p.remainingtime, p.arrivaltime))

        # Run the chosen process for exactly 1 time unit
        start = time
        end = time + 1
        time = end
        current.remainingtime -= 1

        # Update the Gantt chart (merge blocks if same process continued)
        if last_pid == current.processid and gantt:
            pid, s, e = gantt[-1]
            gantt[-1] = (pid, s, e + 1)
        else:
            gantt.append((current.processid, start, end))
            last_pid = current.processid

        # If the process is finished, record completion time
        if current.remainingtime == 0:
            current.completiontime = time
            completed += 1

    # Display results
    total_wt = 0
    total_tat = 0

    print("\nPreemptive SJF Scheduling Results")
    print_gantt_chart(gantt)
    print("PID\tAT\tBT\tCT\tTAT\tWT")

    for p in processes:
        tat = p.completiontime - p.arrivaltime      # Turnaround Time = CT - AT 
        wt = tat - p.bursttime                      # Waiting Time = TAT - BT

        total_tat += tat
        total_wt += wt

        print(f"{p.processid}\t{p.arrivaltime}\t{p.bursttime}\t{p.completiontime}\t{tat}\t{wt}")

    print(f"\nAverage Turnaround Time: {total_tat / n:.2f}")
    print(f"Average Waiting Time   : {total_wt / n:.2f}\n")


# ===============================================================
#  PROCESS INPUT HANDLER
#  Handles user input and creates the list of processes.
# ===============================================================
def input_processes() -> List[Process]:
    processes: List[Process] = []

    # Ask the user for how many processes to enter
    while True:
        try:
            n = int(input("Enter number of processes: "))
            if n <= 0:
                print("Please enter a positive number.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a whole number.")

    print("Enter Arrival Time and Burst Time for each process:")

    for i in range(n):
        pid = f"P{i+1}"

        while True:
            try:
                at = int(input(f"  Arrival time for {pid}: "))
                break
            except ValueError:
                print("Arrival time must be an integer.")

        while True:
            try:
                bt = int(input(f"  Burst time for {pid}: "))
                break
            except ValueError:
                print("Burst time must be an integer.")

        processes.append(Process(pid, at, bt))

    return processes


# ===============================================================
#  MAIN MENU
#  The user choose which scheduling algorithm to try.
# ===============================================================
def main():
    while True:
        print("\n--------------------------------")
        print(" CPU Scheduling Simulator")
        print("--------------------------------")
        print("[1] FCFS Scheduling")
        print("[2] Preemptive SJF Scheduling")
        print("[0] Exit Program")
        print("--------------------------------")

        choice = input("Enter your choice (1, 2, or 0): ").strip()

        if choice == "1":
            procs = input_processes()
            fcfs_scheduling(procs)

        elif choice == "2":
            procs = input_processes()
            preemptive_sjf_scheduling(procs)

        elif choice == "0":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid option. Please try again.")


# ===============================================================
#  PROGRAM START
# ===============================================================
if __name__ == "__main__":
    main()
