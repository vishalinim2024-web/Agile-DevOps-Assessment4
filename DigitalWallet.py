from datetime import datetime, timedelta


class DigitalWallet:
    def __init__(self):
        self.accounts = {}
        self.transactions = {}
        self.failed_pins = {}
        self.daily_limit = 50000

    # Account creation
    def create_account(self, account_id, name, pin, balance=0):
        if account_id in self.accounts:
            return False, "Account already exists"

        self.accounts[account_id] = {
            "name": name,
            "pin": str(pin),
            "balance": float(balance)
        }

        self.transactions[account_id] = []
        self.failed_pins[account_id] = 0

        return True, "Account created successfully"

    # PIN verification
    def verify_pin(self, account_id, pin):
        if account_id not in self.accounts:
            return False

        if self.accounts[account_id]["pin"] == str(pin):
            self.failed_pins[account_id] = 0
            return True

        self.failed_pins[account_id] += 1
        return False

    # Fraud detection
    def fraud_check(self, account_id, amount):
        now = datetime.now()

        recent_transactions = [
            t for t in self.transactions[account_id]
            if now - t["time"] <= timedelta(minutes=10)
        ]

        reasons = []

        # More than 5 transactions in 10 minutes
        if len(recent_transactions) >= 5:
            reasons.append("More than 5 transactions in 10 minutes")

        # Large transaction
        if amount > 25000:
            reasons.append("Large transaction")

        # Multiple failed PIN attempts
        if self.failed_pins[account_id] >= 3:
            reasons.append("Multiple failed PIN attempts")

        # Unusual transaction amount
        if amount > self.accounts[account_id]["balance"] * 0.8:
            reasons.append("Unusual transaction amount")

        return reasons

    # Daily transaction amount
    def daily_transaction_total(self, account_id):
        today = datetime.now().date()

        total = 0

        for transaction in self.transactions[account_id]:
            if transaction["time"].date() == today:
                total += transaction["amount"]

        return total

    # Deposit
    def deposit(self, account_id, amount):
        if account_id not in self.accounts:
            return "Account not found"

        if amount <= 0:
            return "Invalid amount"

        if self.daily_transaction_total(account_id) + amount > self.daily_limit:
            return "Daily transaction limit exceeded"

        self.accounts[account_id]["balance"] += amount

        self.transactions[account_id].append({
            "type": "Deposit",
            "amount": amount,
            "time": datetime.now(),
            "status": "SUCCESS"
        })

        return "Deposit successful"

    # Withdrawal
    def withdraw(self, account_id, amount, pin):
        if account_id not in self.accounts:
            return "Account not found"

        if not self.verify_pin(account_id, pin):
            return "Invalid PIN"

        if amount <= 0:
            return "Invalid amount"

        if amount > self.accounts[account_id]["balance"]:
            return "Insufficient balance"

        if self.daily_transaction_total(account_id) + amount > self.daily_limit:
            return "Daily transaction limit exceeded"

        fraud_reasons = self.fraud_check(account_id, amount)

        self.accounts[account_id]["balance"] -= amount

        status = "SUCCESS"

        if fraud_reasons:
            status = "SUSPICIOUS"

        self.transactions[account_id].append({
            "type": "Withdrawal",
            "amount": amount,
            "time": datetime.now(),
            "status": status,
            "fraud_reasons": fraud_reasons
        })

        if fraud_reasons:
            return "Withdrawal successful - SUSPICIOUS TRANSACTION: " + ", ".join(fraud_reasons)

        return "Withdrawal successful"

    # Money transfer
    def transfer(self, sender, receiver, amount, pin):
        if sender not in self.accounts:
            return "Sender account not found"

        if receiver not in self.accounts:
            return "Receiver account not found"

        if not self.verify_pin(sender, pin):
            return "Invalid PIN"

        if amount <= 0:
            return "Invalid amount"

        if amount > self.accounts[sender]["balance"]:
            return "Insufficient balance"

        if self.daily_transaction_total(sender) + amount > self.daily_limit:
            return "Daily transaction limit exceeded"

        fraud_reasons = self.fraud_check(sender, amount)

        self.accounts[sender]["balance"] -= amount
        self.accounts[receiver]["balance"] += amount

        status = "SUCCESS"

        if fraud_reasons:
            status = "SUSPICIOUS"

        self.transactions[sender].append({
            "type": "Transfer Sent",
            "amount": amount,
            "time": datetime.now(),
            "status": status,
            "receiver": receiver,
            "fraud_reasons": fraud_reasons
        })

        self.transactions[receiver].append({
            "type": "Transfer Received",
            "amount": amount,
            "time": datetime.now(),
            "status": "SUCCESS",
            "sender": sender
        })

        if fraud_reasons:
            return "Transfer successful - SUSPICIOUS TRANSACTION: " + ", ".join(fraud_reasons)

        return "Transfer successful"

    # Balance verification
    def check_balance(self, account_id, pin):
        if account_id not in self.accounts:
            return "Account not found"

        if not self.verify_pin(account_id, pin):
            return "Invalid PIN"

        return f"Current balance: Rs.{self.accounts[account_id]['balance']:.2f}"

    # Transaction history
    def transaction_history(self, account_id):
        if account_id not in self.accounts:
            return "Account not found"

        print("\n--- TRANSACTION HISTORY ---")

        if not self.transactions[account_id]:
            print("No transactions found")
            return

        for transaction in self.transactions[account_id]:
            print(
                f"{transaction['type']} | "
                f"Rs.{transaction['amount']:.2f} | "
                f"{transaction['status']} | "
                f"{transaction['time'].strftime('%H:%M:%S')}"
            )


# ---------------- MAIN PROGRAM ----------------

wallet = DigitalWallet()

print("================================")
print("       DIGITAL WALLET SYSTEM")
print("================================")

wallet.create_account("A101", "Vishalini", "1706", 50000)
wallet.create_account("A102", "User2", "1234", 20000)

print("\n1. Deposit")
print(wallet.deposit("A101", 5000))

print("\n2. Withdrawal")
print(wallet.withdraw("A101", 3000, "1706"))

print("\n3. Money Transfer")
print(wallet.transfer("A101", "A102", 5000, "1706"))

print("\n4. Balance Verification")
print(wallet.check_balance("A101", "1706"))

print("\n5. Transaction History")
wallet.transaction_history("A101")

print("\n6. Fraud Detection Test")
print(wallet.withdraw("A101", 30000, "1706"))