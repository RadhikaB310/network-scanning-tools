import subprocess
import shutil

# Check if Nmap is installed
def check_nmap():
    if shutil.which("nmap") is None:
        print("Nmap is not installed. Please install it first.")
        return False
    return True


# Run Nmap scan
def run_scan(command):
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=60)
        return result.stdout
    except subprocess.TimeoutExpired:
        return "Scan timed out."


# Save results to file
def save_results(output):
    choice = input("Save results to file? (y/n): ")
    if choice.lower() == "y":
        with open("nmap_results.txt", "w") as f:
            f.write(output)
        print("Results saved to nmap_results.txt")


# Main program
if __name__ == "__main__":

    print("=== Nmap Scanner ===")

    if not check_nmap():
        exit()

    target = input("Enter target IP or network: ")

    print("\nSelect Scan Type:")
    print("1. Host Discovery (-sn)")
    print("2. Default Port Scan")
    print("3. Custom Port Range")
    print("4. Service Version Detection (-sV)")
    print("5. OS Detection (-O)")

    choice = input("Enter choice (1-5): ")

    # Build command based on choice
    if choice == "1":
        command = ["nmap", "-sn", target]

    elif choice == "2":
        command = ["nmap", target]

    elif choice == "3":
        ports = input("Enter port range (e.g., 20-80): ")
        command = ["nmap", "-p", ports, target]

    elif choice == "4":
        command = ["nmap", "-sV", target]

    elif choice == "5":
        command = ["nmap", "-O", target]

    else:
        print("Invalid choice")
        exit()

    print("\nRunning scan...\n")

    output = run_scan(command)

    print(output)

    save_results(output)
