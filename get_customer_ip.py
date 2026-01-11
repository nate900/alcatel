import netmiko

# need a few pieces of info before looking up customer in head router

# get inner and outer vlans

# command to be run 
# show service id 1001 dhcp lease-state | match lag-90:outer.inner

host = {
    "device_type":"alcatel",
    "ip":"69.12.21.34",
    "username":"something",
    "password":"something"
}

def get_input():
    valid = False
    inner_vlan = ""
    outer_vlan = ""
    while(not valid):
        inner_vlan = input("Please enter customer's inner vlan (found in customer link): ")
        outer_vlan = input("Please enter outer vlan (also found in customer link): ")
        valid = validate_input(inner_vlan, outer_vlan)
    return {"inner":f"{inner_vlan}","outer":f"{outer_vlan}"}

def get_cx_ip(inner, outer):
    cmd = f"show service id 1001 dhcp lease-state | match lag-90:{outer}.{inner}"
    with netmiko.ConnectHandler(**host) as device:
        ip = device.send_command(cmd)
        print(ip)

def validate_input(inner_vlan, outer_vlan):
    valid = False
    try:
        inner = int(inner_vlan)
        outer = int(outer_vlan)
        if (outer > 4095):
            print("The Value of your outer vlan must be below 4096")
            return valid
        if (inner > 4095):
            print("The Value of your inner vlan must be below 4096")
            return valid
        
    except ValueError:
        print("Enter a number for both your inner and outer vlan")
        return valid
    valid = True
    return valid

if __name__ == "__main__":
    get_cx_ip(**get_input())