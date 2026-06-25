import requests
import dotenv
import os
from datetime import datetime

"""
straightforward script that returns the quota for your z.ai coding plan usage

"""

dotenv.load_dotenv()


def progress_bar(percentage, width=30):
    filled = int(width * percentage / 100)
    bar = "█" * filled + "░" * (width - filled)
    return f"[{bar}] {percentage}%"


zai_url = "https://api.z.ai/api/monitor/usage/quota/limit"
api_key = os.getenv("API_KEY")

custom_headers = {
    "Authorization": api_key,
    "Accept-Language": "en-US,en",
    "Content-Type": "application/json"
}

response = requests.get(zai_url, headers=custom_headers)
data = response.json()["data"]

print(f"Plan level: {data['level']}\n")

for limit in data["limits"]:
    limit_type = limit["type"]
    print(f"[{limit_type}]")
    if "usage" in limit:
        print(f"  usage:         {limit['usage']}")
        print(f"  remaining:     {limit['remaining']}")
    if "currentValue" in limit:
        print(f"  current value: {limit['currentValue']}")
    if "usageDetails" in limit:
        print("  usage details:")
        for detail in limit["usageDetails"]:
            print(f"    {detail['modelCode']}: {detail['usage']}")
    if limit_type == "TOKENS_LIMIT":
        print(f"  {progress_bar(limit['percentage'])}")
    else:
        print(f"  percentage:    {limit['percentage']}%")
    print(f"  next reset:    {datetime.fromtimestamp(limit['nextResetTime'] / 1000)}\n")
