import requests
from datetime import datetime, timedelta

def get_recent_alerts(api_url):
    cutoff_time = datetime.now() - timedelta(hours=24)
    
    try:
        response = requests.get(api_url, timeout=5)
        response.raise_for_status() # Check for HTTP errors
        
        alerts = response.json()
        recent_alerts = []
        
        for alert in alerts:
            # Assuming alert['timestamp'] is ISO format
            alert_time = datetime.fromisoformat(alert['timestamp'])
            if alert_time > cutoff_time:
                recent_alerts.append(alert)
                
        return recent_alerts
        
    except requests.exceptions.RequestException as e:
        print(f"API Error: {e}")
        return []

if __name__ == "__main__":
    alerts = get_recent_alerts("https://api.caas.internal/alerts")
    print(alerts)