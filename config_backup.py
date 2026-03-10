from netmiko import ConnectHandler
device = {
   "device_type": "cisco_ios",
   "host": "10.10.10.1",
   "username": "admin",
   "password": "password"
}
connection = ConnectHandler(**device)
output = connection.send_command("show version")
print(output)
connection.disconnect()
