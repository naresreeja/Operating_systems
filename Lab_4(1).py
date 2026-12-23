# Process ID, Arrival Time, Burst Time, Priority

processes = [
    ["P1", 0, 5, 2],
    ["P2", 1, 3, 3],
    ["P3", 2, 8, 1],
    ["P4", 3, 6, 4]
]


# 1. First-Come, First-Served
def fcfs():
    time = 0
    completion = {}

    pending = sorted(processes, key=lambda p: p[1])

    for p in pending:
        time = max(time, p[1])
        time = time + p[2]
        completion[p[0]] = time

    display("FCFS", completion)

# Common function to display results
def display(name, completion):
    print("\n" + name)
    print("PID\tAT\tBT\tPR\tCT\tWT\tTAT")

    total_wt = 0
    total_tat = 0

    for p in processes:
        pid, at, bt, pr = p

        ct = completion[pid]
        tat = ct - at
        wt = tat - bt

        total_wt += wt
        total_tat += tat

        print(pid, at, bt, pr, ct, wt, tat, sep="\t")

    n = len(processes)

    print("Average WT:", total_wt / n)
    print("Average TAT:", total_tat / n)


# Execute all four algorithms
fcfs()
