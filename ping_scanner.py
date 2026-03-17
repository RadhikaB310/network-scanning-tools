import subprocess
import platform

# Function to ping a host
def ping_host(host):
    system = platform.system()

    # Choose correct parameter for OS
    if system == "Windows":
        param = "-n"
    else:
        param = "-c"

    command = ["ping", param, "4", host]

    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=10)
        output = result.stdout.lower()

        # Check if host is reachable
        if "ttl" in output:
            status = "Reachable"
        else:
            status = "Not Reachable"

        # Extract average time
        avg_time = "N/A"
        lines = output.split("\n")

        for line in lines:
            if "avg" in line or "average" in line:
                avg_time = line.strip()

        return status, avg_time

    except Exception as e:
        return "Error", str(e)


# Main program
if __name__ == "__main__":
    print("=== Ping Scanner ===")

    hosts = input("Enter host(s) (comma separated): ")
    host_list = hosts.split(",")

    for host in host_list:
        host = host.strip()

        status, avg = ping_host(host)

        print("\nHost:", host)
        print("Status:", status)
        print("Average Time:", avg)
        print("----------------------")
