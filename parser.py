import re

f = open("server.log", "r")

lines = f.readlines()
f.close() 

pattern = r"Failed password.*from\s([0-9]+\.[0-9]+\.[0-9]+\.[0-9]+)"

bad_ips = {}

for x in lines:

    check = re.search(pattern, x)

    if check:

        ip = check.group(1) 
        
        if ip in bad_ips:

            bad_ips[ip] = bad_ips[ip] + 1
        else:
            bad_ips[ip] = 1

print("ALERT REPORT")

for ip, count in bad_ips.items():
    
    if count > 5:

        print(f"Bro someone is hacking: {ip} failed {count} times")
