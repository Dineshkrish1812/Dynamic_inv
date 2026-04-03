#!/usr/bin/env python3

import json

with open("inventory/devices.json") as f:
    data = json.load(f)

inventory = {
    "cisco": {"hosts": []},
    "_meta": {"hostvars": {}}
}

for device in data["devices"]:
    name = device["name"]
    ip = device["ip"]

    inventory["cisco"]["hosts"].append(name)
    inventory["_meta"]["hostvars"][name] = {
        "ansible_host": ip,
        "ansible_user": "developer",
        "ansible_password": "C1sco12345",
        "ansible_network_os": "iosxr",
        "ansible_connection": "network_cli"
    }

print(json.dumps(inventory))