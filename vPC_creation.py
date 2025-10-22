from netmiko import ConnectHandler
from getpass import getpass

# Get login info
username = input("Enter your username: ")
password = getpass("Enter your password: ")

# Device info
nexus1 = {
    "device_type": "cisco_nxos",
    "ip": "10.10.10.1",
    "username": username,
    "password": password,
}

nexus2 = {
    "device_type": "cisco_nxos",
    "ip": "10.10.10.2",
    "username": username,
    "password": password,
}

# Commands to set up vPC on switch 1
vpc_config_1 = [
    "vpc domain 10",
    "peer-keepalive destination 10.10.10.2 source mgmt0",
    "interface port-channel10",
    "switchport",
    "switchport mode trunk",
    "vpc peer-link",
    "interface Ethernet1/1",
    "switchport",
    "switchport mode trunk",
    "channel-group 10 mode active",
]

# Commands to set up vPC on switch 2
vpc_config_2 = [
    "vpc domain 10",
    "peer-keepalive destination 10.10.10.1 source mgmt0",
    "interface port-channel10",
    "switchport",
    "switchport mode trunk",
    "vpc peer-link",
    "interface Ethernet1/1",
    "switchport",
    "switchport mode trunk",
    "channel-group 10 mode active",
]

# Connect to Nexus 1
print("Connecting to Nexus 1...")
conn1 = ConnectHandler(**nexus1)
output1 = conn1.send_config_set(vpc_config_1)
print(output1)
conn1.save_config()
conn1.disconnect()
print("✅ Nexus 1 configured.\n")

# Connect to Nexus 2
print("Connecting to Nexus 2...")
conn2 = ConnectHandler(**nexus2)
output2 = conn2.send_config_set(vpc_config_2)
print(output2)
conn2.save_config()
conn2.disconnect()
print("✅ Nexus 2 configured.\n")

print("🎉 vPC setup complete on both switches!")
