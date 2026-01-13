import json
import os
from typing import List, Optional
from src.models import Account, UsageLog

DATA_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'accounts.json')

class DataManager:
    def __init__(self, data_file=DATA_FILE):
        self.data_file = data_file
        self.accounts: List[Account] = []
        self.load_data()

    def load_data(self):
        if not os.path.exists(self.data_file):
            self.accounts = []
            return

        try:
            with open(self.data_file, 'r') as f:
                data = json.load(f)
                account_list = data.get('accounts', [])
                self.accounts = [Account.from_dict(acc) for acc in account_list]
        except (json.JSONDecodeError, IOError) as e:
            print(f"Error loading data: {e}")
            self.accounts = []

    def save_data(self):
        data = {
            "accounts": [acc.to_dict() for acc in self.accounts]
        }
        try:
            with open(self.data_file, 'w') as f:
                json.dump(data, f, indent=4)
        except IOError as e:
            print(f"Error saving data: {e}")

    def get_all_accounts(self) -> List[Account]:
        return self.accounts

    def get_account_by_id(self, account_id: str) -> Optional[Account]:
        for acc in self.accounts:
            if acc.id == account_id:
                return acc
        return None

    def add_account(self, account: Account):
        self.accounts.append(account)
        self.save_data()

    def update_account(self, updated_account: Account):
        for i, acc in enumerate(self.accounts):
            if acc.id == updated_account.id:
                self.accounts[i] = updated_account
                self.save_data()
                return True
        return False

    def delete_account(self, account_id: str):
        self.accounts = [acc for acc in self.accounts if acc.id != account_id]
        self.save_data()

    def add_usage_log(self, account_id: str, log: UsageLog):
        account = self.get_account_by_id(account_id)
        if account:
            account.usage_logs.append(log)
            self.save_data()
            return True
        return False
