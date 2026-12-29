from pathlib import Path

base_dir = Path(__file__).resolve().parent

passed = 0
failed = 0
skipped = 0
try:
 with open(base_dir /"results.txt","r") as file:
    for line in file:
        if "Passed" in line:
            passed += 1
        elif "Failed" in line:
            failed += 1
        elif "Skipped" in line:
            skipped += 1
    if passed + failed >0:
        pass_percentage = (passed/(passed + failed))*100
        pass_percentage = f"{pass_percentage:.2f}%"
    else:
        pass_percentage = ("N/A")


    with open(base_dir /"summary.txt","w") as file:
        file.write(f"Passed:{passed}\n")
        file.write(f"Failed:{failed}\n")
        file.write(f"Skipped:{skipped}\n")
        file.write(f"Pass Percentage:{pass_percentage}\n")
except FileNotFoundError:
    print("No File Found")
finally:
    print("Execution Completed")      
