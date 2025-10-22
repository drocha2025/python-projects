from netmiko import ConnectHandler

# Router info (edit these)
router = {
    "device_type": "cisco_ios",
    "host": "192.168.56.101",
    "username": "admin",
    "password": "cisco",
}

print(f"Connecting to {router['host']}...")

# Establish SSH connection
connection = ConnectHandler(**router)

# Disable paging and get the running configuration
connection.send_command("terminal length 0")
output = connection.send_command("show running-config")

# Save to file
with open("router_backup.txt", "w") as f:
    f.write(output)

print("✅ Backup saved as router_backup.txt")

# Disconnect
connection.disconnect()
