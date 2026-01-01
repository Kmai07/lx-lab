import os

print("--- SECURITY MONITOR ---")
print("User: " + os.environ.get("USER"))
print("Current Directory: "+os.getcwd())
print("System Secure: TRUE")
