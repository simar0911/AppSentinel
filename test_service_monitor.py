
import json

from aws.service_monitor_engine import monitor_services

sample_logs = """
INFO: User login successful
ERROR: Authentication failed for user
WARNING: API response time is slow
ERROR: Database connection failed
INFO: Payment transaction completed
WARNING: User profile loading slowly
"""

result = monitor_services(sample_logs)

print(json.dumps(result, indent=4))
