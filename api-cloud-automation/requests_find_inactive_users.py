import requests
from datetime import datetime, timedelta

def find_inactive_users(api_url, days_inactive=90):
    # Calculate the cutoff date
    cutoff_date = datetime.now() - timedelta(days=days_inactive)
    
    # Use a Session for connection pooling (Performance Pro-tip)
    session = requests.Session()
    session.headers.update({'Authorization': 'Bearer CAAS_API_TOKEN'})
    
    inactive_users = []
    page = 1
    
    while True:
        try:
            # Simulated URL: https://api.caas.internal/users?page=1
            print(f"Fetching page {page}...")
            response = session.get(api_url, params={'page': page}, timeout=5)
            response.raise_for_status() # Raises error for 4xx/5xx codes
            
            data = response.json()
            users = data.get('users', [])
            
            # Break loop if no more users
            if not users:
                break
            
            for user in users:
                # user['last_login'] format: '2023-05-01T10:00:00'
                last_login = datetime.fromisoformat(user['last_login'])
                
                if last_login < cutoff_date:
                    inactive_users.append(user['email'])
            
            # Check for next page indicator (depends on API design)
            if not data.get('has_next_page'):
                break
                
            page += 1

        except requests.exceptions.RequestException as e:
            print(f"API Error on page {page}: {e}")
            break
            
    return inactive_users

if __name__ == "__main__":
    inactive_users = find_inactive_users("https://api.caas.internal/users?page=1")
    print(inactive_users)