from netmiko import ConnectHandler
from getpass import getpass
# Ask for credentials
ip = input("Enter switch IP: ")
username = input("Enter username: ")
password = getpass("Enter password: ")
# Device details
cisco_switch = {
    "device_type": "cisco_ios",
    "host": ip,
    "username": username,
    "password": password,
}
# Connect to device
net_connect = ConnectHandler(**cisco_switch)
# Enter enable mode
net_connect.enable()
# VLAN details
vlan_id = input("Enter VLAN ID: ")
vlan_name = input("Enter VLAN Name: ")
# Configuration commands
commands = [
    f"vlan {vlan_id}",
    f"name {vlan_name}",
]
# Send config
output = net_connect.send_config_set(commands)
print(output)
# Save config
save_output = net_connect.save_config()
print(save_output)
# Disconnect
net_connect.disconnect()