# imports pthon's native library to handle JSON structured data.
import json
# Directory address
WAZUH_JSON_LOGS = "C:/Users/lenovo/Desktop/python.py/JSON_PYTHON_READING/WAZUH_REAL.json"
print(f"Initialising scan on: '{WAZUH_JSON_LOGS}'...\n") # progress indicator.
# opening the file as a log file safely without crashing if an object is missing.
with open(WAZUH_JSON_LOGS, "r") as log_file: 

    print("reading files please waith...\n")
#Engine the reads file characters as string & load it to an indexed event data python dictionary variable. 
    data = json.load(log_file)

    if isinstance(data, list):

        log_entries = data

    else:

        log_entries = [data]

        for event_data in log_entries:

            event = event_data.get("_source", {})

            agent_name = event.get("agent", {}).get("name")
            agent_id = event.get("agent", {}).get("id")
            agent_ip = event.get("agent", {}).get("ip")
            manager = event.get("manager", {}).get("name")
            alert_level = event.get("rule", {}).get("level")
            location = event.get("location", {})
            
            
            print(f"agent : {agent_name}...\n")
            print(f"ip address of endpoint : {agent_id}")
            print(f"ip address of endpoint : {agent_ip}...\n")
            print(f"manager name :{manager}...\n")
            print(f"system log : {location}")
            print("successfully scanned the json logs 100%")

        

            
        





