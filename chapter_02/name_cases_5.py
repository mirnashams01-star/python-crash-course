name="  \tMirna Taha\n  "
print(name)
print(name.lstrip())
print(name.rstrip())
print(name.strip())

print(f"|{name.rstrip()}|")

raw_target = " \tEXAMPLE.com\n  "
print("Target:" + raw_target.lower().strip())
print(f"[+] Target: {raw_target.strip().lower()}")

user="admin"

print("User: {user}")
print(f"User: {user}")

port = 80
print(f"Port {port} is open")  #Port 80 is open 
print("Port {port} is open")   #Port {port} is open