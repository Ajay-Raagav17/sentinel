import subprocess

def run_tool(command):
    try:
        # Example: nmap scan on IP/domain
        if "nmap" in command.lower():
            return subprocess.getoutput(f"nmap {command.split()[-1]}")
        elif "whois" in command.lower():
            return subprocess.getoutput(f"whois {command.split()[-1]}")
        elif "traceroute" in command.lower():
            return subprocess.getoutput(f"traceroute {command.split()[-1]}")
        else:
            return "Tool not recognized or supported."
    except Exception as e:
        return f"Error running tool: {str(e)}"
