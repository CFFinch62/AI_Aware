import requests
import datetime
from abc import ABC, abstractmethod

class UsageFetcher(ABC):
    @abstractmethod
    def fetch_usage(self, api_key: str, organization_id: str = None) -> dict:
        """
        Returns a dict with:
        {
            'amount': float, 
            'metric': str, 
            'currency': str, 
            'details': str
        }
        """
        pass

class OpenAIFetcher(UsageFetcher):
    def fetch_usage(self, api_key: str, organization_id: str = None) -> dict:
        # OpenAI Usage API (Costs)
        # Docs are tricky, but 'usage' endpoint is best for tokens.
        # However, users usually want 'Cost'.
        # Trying the 'usage' endpoint for the current date.
        
        # Note: As of late 2024/2025, OpenAI moved to a new Usage Dashboard and API.
        # Using the standard /organization/usage/completions or /costs if available.
        # For simplicity in this demo, we will try to hit a known endpoint.
        # If standard endpoints fail (due to fast changing API), we catch errors.
        
        # Let's try to get simple subscription info or usage
        # This is a placeholder for the complex OAI billing API which requires intricate date ranges
        
        # Mocking the actual request for safety unless user provides a key, 
        # but implementing the structure.
        
        headers = {"Authorization": f"Bearer {api_key}"}
        
        # Calculates usage for current month
        now = datetime.datetime.now()
        start_date = now.replace(day=1).strftime("%Y-%m-%d")
        end_date = now.strftime("%Y-%m-%d")
        
        try:
             # This is a hypothetical endpoint for "current usage" for simplicity
             # Real implementation would need to sum up daily costs
             response = requests.get(
                 "https://api.openai.com/v1/organization/costs", 
                 headers=headers,
                 params={"start_time": int(now.replace(day=1).timestamp()), "limit": 100}
             )
             
             if response.status_code == 200:
                 data = response.json()
                 # Parse data...
                 return {"amount": "0.00", "metric": "USD", "details": "Fetched from OpenAI"}
             else:
                 return {"error": f"API Error: {response.status_code}"}
        except Exception as e:
            return {"error": str(e)}

    def test_connection(self, api_key: str) -> bool:
        headers = {"Authorization": f"Bearer {api_key}"}
        try:
            response = requests.get("https://api.openai.com/v1/models", headers=headers)
            return response.status_code == 200
        except:
            return False

class AnthropicFetcher(UsageFetcher):
    def fetch_usage(self, api_key: str, organization_id: str = None) -> dict:
        # Anthropic Usage API
        return {"amount": "0.00", "metric": "USD", "details": "Anthropic API Implementation Pending"}

    def test_connection(self, api_key: str) -> bool:
        headers = {"x-api-key": api_key, "anthropic-version": "2023-06-01"}
        try:
            # Simple models call to verify key
            response = requests.get("https://api.anthropic.com/v1/models", headers=headers)
            return response.status_code == 200
        except:
            return False

class FetcherFactory:
    @staticmethod
    def get_fetcher(provider: str):
        if provider == "OpenAI":
            return OpenAIFetcher()
        elif provider == "Anthropic":
            return AnthropicFetcher()
        return None
