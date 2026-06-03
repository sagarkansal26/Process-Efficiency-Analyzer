def get_process_data():
    steps = []
    n = int(input("Enter number of process steps: "))
    for i in range(n):
        name = input(f'Step {i+1} name: ')
        time = int(input(f"Step {i + 1} time (mins): "))
        steps.append({'name': name, 'time': time})
    return steps



def analyze_process(steps):
    total_time = sum(step['time'] for step in steps)
    avg_time = total_time / len(steps)
    bottleneck = max(steps, key=lambda step: step['time'])

    result = {
        'total_time': total_time,
        'avg_time': avg_time,
        'bottleneck': bottleneck['name'],
        'bottleneck_time': bottleneck['time']
    }
    return result


steps = get_process_data()
analysis = analyze_process(steps)

print(f"\n--- PROCESS ANALYSIS REPORT ---")
print(f"Total Process Time : {analysis['total_time']} mins")
print(f"Average Step Time  : {analysis['avg_time']:.1f} mins")
print(f"Bottleneck Step    : {analysis['bottleneck']} ({analysis['bottleneck_time']} mins)")

print(f"\n--- STEP BY STEP BREAKDOWN ---")
for step in steps:
    efficiency = (step['time'] / analysis['total_time']) * 100
    flag = " *** ABOVE AVERAGE ***" if step['time'] > analysis['avg_time'] else ""
    print(f"{step['name']:20} | {step['time']} mins | {efficiency:.1f}% of total{flag}")

print(f"\n--- VERDICT ---")
if analysis['avg_time'] <= 3:
    print("Process Status: EFFICIENT")
elif analysis['avg_time'] <= 6:
    print("Process Status: NEEDS IMPROVEMENT")
else:
    print("Process Status: CRITICAL - Immediate review required")