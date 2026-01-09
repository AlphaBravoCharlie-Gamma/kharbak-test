import subprocess
import os
import shlex

class VulnerableSystemCommands:
    
    def ping_host_vulnerable(self, hostname):
        command = f"ping -c 1 {hostname}"
        print(f"[VULNERABLE] Executing: {command}")
        result = os.system(command)
        return result
    
    def list_files_vulnerable(self, directory):
        command = f"ls -la {directory}"
        print(f"[VULNERABLE] Executing: {command}")
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        return result.stdout
    
    def process_file_vulnerable(self, filename):
        """
        VULNERABLE: User input in command string
        Attack example: filename = "file.txt; whoami; echo"
        """
        command = f"cat {filename} | wc -l"
        print(f"[VULNERABLE] Executing: {command}")
        return os.popen(command).read()


class SecureSystemCommands:
    
    def ping_host_secure(self, hostname):
        if not hostname.replace('.', '').replace('-', '').isalnum():
            raise ValueError("Invalid hostname")
        
        command = ["ping", "-c", "1", hostname]
        print(f"[SECURE] Executing: {command}")
        result = subprocess.run(command, capture_output=True, text=True)
        return result.stdout
    
    def list_files_secure(self, directory):
        safe_directory = os.path.abspath(directory)
        allowed_base = os.path.abspath("/tmp")
        
        if not safe_directory.startswith(allowed_base):
            raise ValueError("Access denied: Directory outside allowed path")
        
        command = ["ls", "-la", safe_directory]
        print(f"[SECURE] Executing: {command}")
        result = subprocess.run(command, capture_output=True, text=True)
        return result.stdout


if __name__ == "__main__":
    print("=" * 60)
    print("COMMAND INJECTION DEMONSTRATION")
    print("=" * 60)

    vuln_cmd = VulnerableSystemCommands()

    print("\n[*] Command Injection attack:")
    malicious_input = "127.0.0.1; echo 'HACKED!' > /tmp/pwned.txt; cat /tmp/pwned.txt"
    print(f"Attack payload: {malicious_input}")
