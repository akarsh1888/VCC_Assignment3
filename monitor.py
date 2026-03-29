import psutil
import time
import subprocess
import logging
import os

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

THRESHOLD = 75.0
CONSECUTIVE_BREACHES = 0
MAX_BREACHES = 3 
IS_SCALED = False

def trigger_cloud_burst():
    global IS_SCALED
    if IS_SCALED:
        return
    
    logging.info("CRITICAL: CPU threshold exceeded! Initiating GCP...")
    try:
        subprocess.run(["terraform", "apply", "-auto-approve"], check=True)
        logging.info("Cloud burst successful. GCP instance is provisioning.")
        IS_SCALED = True
    except subprocess.CalledProcessError as e:
        logging.error(f"Failed to burst to cloud: {e}")

while True:
    cpu_usage = psutil.cpu_percent(interval=2)
    logging.info(f"Current Local CPU Usage: {cpu_usage}%")
    
    if cpu_usage > THRESHOLD:
        CONSECUTIVE_BREACHES += 1
        logging.warning(f"High CPU detected! Breach count: {CONSECUTIVE_BREACHES}/{MAX_BREACHES}")
        if CONSECUTIVE_BREACHES >= MAX_BREACHES:
            trigger_cloud_burst()
    else:
        CONSECUTIVE_BREACHES = 0