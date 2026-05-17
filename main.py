# CPU Idle vs Busy Time Analyzer (FCFS + Visuals)

import matplotlib.pyplot as plt

n = int(input("Enter number of processes: "))

processes = []

# Input
for i in range(n):
    print(f"\nProcess P{i+1}")
    at = int(input("Arrival Time: "))
    bt = int(input("Burst Time: "))
    processes.append((i+1, at, bt))  # (PID, AT, BT)

# Sort by arrival time (FCFS)
processes.sort(key=lambda x: x[1])

time = 0
idle_time = 0
busy_time = 0
timeline = []

# Core logic
for pid, at, bt in processes:
    
    # Idle condition
    if time < at:
        timeline.append(("Idle", time, at))
        idle_time += (at - time)
        time = at

    # Process execution
    start = time
    time += bt
    busy_time += bt
    timeline.append((f"P{pid}", start, time))

# Final calculations
total_time = time
cpu_utilization = (busy_time / total_time) * 100

# Results
print("\n--- Results ---")
print("Total Time:", total_time)
print("Busy Time:", busy_time)
print("Idle Time:", idle_time)
print("CPU Utilization: {:.2f}%".format(cpu_utilization))

# Timeline print
print("\n--- Execution Timeline ---")
for task, start, end in timeline:
    print(f"{task} : {start} -> {end}")

# Simple text visual
print("\n--- Text Visualization ---")
for task, start, end in timeline:
    length = end - start
    block = "█" * length
    print(f"{task:5}: {block} ({start}-{end})")

# -----------------------------
# 📊 MATPLOTLIB GANTT CHART
# -----------------------------

labels = []
start_times = []
durations = []
colors = []

for task, start, end in timeline:
    labels.append(task)
    start_times.append(start)
    durations.append(end - start)
    
    if task == "Idle":
        colors.append("red")
    else:
        colors.append("green")

plt.figure(figsize=(10, 2))

for i in range(len(labels)):
    plt.barh(0, durations[i], left=start_times[i], color=colors[i])
    plt.text(start_times[i] + durations[i]/2, 0, labels[i],
             ha='center', va='center', color='white', fontsize=10)

plt.yticks([])
plt.xlabel("Time")
plt.title("CPU Scheduling Timeline (Idle vs Busy)")

plt.show()