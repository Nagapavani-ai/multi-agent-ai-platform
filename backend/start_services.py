import subprocess
import time
import os
from pathlib import Path
import signal
import sys

# Dictionary of services and their ports
SERVICES = {
    'gateway': 5000,
    'health': 5001,
    'education': 5002,
    'finance': 5003,
    'agriculture': 5004,
    'cybersecurity': 5005,
    'ecommerce': 5006,
    'energy': 5007,
    'entertainment': 5008,
    'hospitality': 5009,
    'legal': 5010,
    'manufacturing': 5011,
    'realestate': 5012,
    'research': 5013,
    'retail': 5014,
    'sports': 5015,
    'telecommunications': 5016,
    'transportation': 5017
}

# Store process objects
processes = {}

def start_service(service_name, port):
    """Start a service with the specified port"""
    script_dir = Path(os.path.dirname(os.path.abspath(__file__)))
    service_dir = script_dir / (f"{service_name}_agent" if service_name != 'gateway' else 'gateway')
    if not service_dir.exists():
        print(f"Warning: {service_dir} directory not found, skipping...")
        return None

    app_path = service_dir / 'app.py'
    if not app_path.exists():
        print(f"Warning: {app_path} not found, skipping...")
        return None

    env = os.environ.copy()
    env['PORT'] = str(port)
    # Ensure backend root is on PYTHONPATH so agents can import `common` and other shared modules
    env['PYTHONPATH'] = str(script_dir)
    
    try:
        # Use the same python executable that is running this script (ensures venv)
        python_exec = sys.executable
        env['PYTHONPATH'] = f"{str(script_dir)};{env.get('PYTHONPATH', '')}"
        process = subprocess.Popen(
            [python_exec, str(app_path)],
            env=env,
            cwd=str(service_dir)
        )
        print(f"Started {service_name} service on port {port}")
        return process
    except Exception as e:
        print(f"Error starting {service_name} service: {e}")
        return None

def stop_services():
    """Stop all running services"""
    for service_name, process in processes.items():
        if process:
            try:
                process.terminate()
                print(f"Stopped {service_name} service")
            except Exception as e:
                print(f"Error stopping {service_name} service: {e}")

def signal_handler(sig, frame):
    """Handle Ctrl+C"""
    print("\nStopping all services...")
    stop_services()
    sys.exit(0)

def main():
    """Main function to start all services"""
    # Register signal handler for Ctrl+C
    signal.signal(signal.SIGINT, signal_handler)
    
    print("Starting all services...")
    
    # Start gateway first
    processes['gateway'] = start_service('gateway', SERVICES['gateway'])
    time.sleep(2)  # Wait for gateway to start
    
    # Start all other services
    for service_name, port in SERVICES.items():
        if service_name != 'gateway':
            processes[service_name] = start_service(service_name, port)
            time.sleep(1)  # Small delay between service starts
    
    print("\nAll services started!")
    print("\nAvailable endpoints:")
    print("-------------------")
    print(f"Gateway API: http://localhost:{SERVICES['gateway']}")
    for service_name, port in SERVICES.items():
        if service_name != 'gateway':
            print(f"{service_name.title()} API: http://localhost:{port}")
    
    print("\nPress Ctrl+C to stop all services")
    
    # Keep the script running
    while True:
        time.sleep(1)

if __name__ == "__main__":
    main()