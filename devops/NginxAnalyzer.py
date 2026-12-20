import re
import yaml

requests_per_ip = {}
errors_404 = {}

# group 1 = IP address, group 2 = status code
pattern = re.compile(r'^(\S+) .*?" (\d{3}) ')

with open("access.log") as f:
    for line in f:
        match = pattern.match(line)
        if match:
            ip = match.group(1)
            status = match.group(2)

            requests_per_ip[ip] = requests_per_ip.get(ip, 0) + 1
            if status == "404":
                errors_404[ip] = errors_404.get(ip, 0) + 1

# keep only IPs with more than 50 404 errors
blocked = {}
for ip in errors_404:
    if errors_404[ip] > 50:
        blocked[ip] = errors_404[ip]

with open("blocked_ips.yaml", "w") as f:
    yaml.dump({"blocked_ips": blocked}, f)

print(requests_per_ip)
print(blocked)