import subprocess
import platform

def get_arp_table():
    system = platform.system()

    # Choose command based on OS
    if system == "Windows":
        command = ["arp", "-a"]
    else:
        command = ["ip", "neigh"]

    result = subprocess.run(command, capture_output=True, text=True)
    return result.stdout


def parse_arp(output):
    entries = []

    lines = output.split("\n")

    for line in lines:
        parts = line.split()

        # Linux (ip neigh format)
        if len(parts) >= 5 and "lladdr" in line:
            ip = parts[0]
            mac = parts[4]
            entries.append((ip, mac))

        # Windows (arp -a format)
        elif len(parts) >= 2 and "-" in parts[1]:
            ip = parts[0]
            mac = parts[1]
            entries.append((ip, mac))

    return entries


def display(entries):
    print("\n=== ARP TABLE ===")
    print("{:<20} {:<20}".format("IP Address", "MAC Address"))
    print("-" * 40)

    for ip, mac in entries:
        print("{:<20} {:<20}".format(ip, mac))

    print("\nTotal Entries:", len(entries))


def save_to_file(entries):
    choice = input("Do you want to save results to file? (y/n): ")

    if choice.lower() == "y":
        with open("arp_results.txt", "w") as f:
            for ip, mac in entries:
                f.write(f"{ip} - {mac}\n")
        print("Results saved to arp_results.txt")


if __name__ == "__main__":
    output = get_arp_table()
    entries = parse_arp(output)

    display(entries)
    save_to_file(entries)
