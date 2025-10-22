#!/usr/bin/env python3
from netmiko import ConnectHandler
from getpass import getpass

# Ask for device details
ip = input("Router IP address: ")
username = input("Username: ")
password = getpass("Password: ")

# Define the device
device = {
    "device_type": "cisco_ios",
    "host": ip,
    "username": username,
    "password": password,
}

# Connect and run command
connection = ConnectHandler(**device)
output = connection.send_command("show ip route")
connection.disconnect()

# Print the result
print("\n=== Show IP Route ===\n")
print(output)