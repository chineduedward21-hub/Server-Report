import json
import csv
def load_servers(filename="servers.json"):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"Error: '{filename}' was not found.")
        return []
def count_statuses(servers):
    running = 0
    stopped = 0
    for server in servers:
        if server.get("status") == "running":
            running += 1
        elif server.get("status") == "stopped":
            stopped += 1
    return running, stopped

def find_missing_owners(servers):
    missing = []
    for server in servers:
        tags = server.get("tags", {})
        if not tags.get("owner"):
            missing.append(server ["name"])
    return missing

def flag_high_cpu(servers, threshold=80):
    flagged = []
    for server in servers:
        if server.get("cpu", 0) >= threshold:
            flagged.append(server)
        return flagged

def save_report(flagged_servers, filename="report.csv"):
    fieldnames = ["name", "env", "status", "cpu"]
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for server in flagged_servers:
            writer.writerow({
                "name": server["name"],
                "env": server["env"],
                "status": server["status"],
                "cpu": server["cpu"]
            })
servers = load_servers("servers.json")
print(f"Servers: {len(servers)} ")
running, stopped = count_statuses(servers)
print(f"Running: {running}")
print(f"Stopped: {stopped}")
missing_owners = find_missing_owners(servers) 
print(f"Missing owner tag: {', '.join(missing_owners)}")
high_cpu_servers = flag_high_cpu(servers)
high_cpu_names = [s["name"] for s in high_cpu_servers]
print(f"High CPU (80%+): {', '.join(high_cpu_names)}")
save_report(high_cpu_servers)
print("Report saved to report.csv")

