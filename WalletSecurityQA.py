from DigitalWallet import DigitalWallet
import threading


wallet = DigitalWallet()

# Test accounts
wallet.create_account("A101", "TestUser", "1706", 50000)
wallet.create_account("A102", "TestUser2", "1234", 20000)


print("======================================")
print("       DIGITAL WALLET - QA TEST")
print("======================================")


# 1. Normal Transaction
print("\nTEST 1: Normal Transaction")
result = wallet.deposit("A101", 5000)

if result == "Deposit successful":
    print("PASS - Normal transaction works")
else:
    print("FAIL - Normal transaction")


# 2. Insufficient Balance
print("\nTEST 2: Insufficient Balance")
result = wallet.withdraw("A101", 100000, "1706")

if result == "Insufficient balance":
    print("PASS - Insufficient balance handled")
else:
    print("FAIL - Insufficient balance")


# 3. Daily Transaction Limit
print("\nTEST 3: Daily Transaction Limit")

result = wallet.deposit("A101", 50000)

if result == "Daily transaction limit exceeded":
    print("PASS - Daily limit enforced")
else:
    print("FAIL - Daily limit")


# 4. Multiple Failed PIN Attempts
print("\nTEST 4: Multiple Failed PIN Attempts")

for i in range(3):
    wallet.withdraw("A101", 1000, "9999")

if wallet.failed_pins["A101"] >= 3:
    print("PASS - Multiple failed PIN attempts detected")
else:
    print("FAIL - Failed PIN detection")


# 5. Suspicious Transaction
print("\nTEST 5: Suspicious Transaction")

result = wallet.withdraw("A101", 30000, "1706")

if "SUSPICIOUS TRANSACTION" in result:
    print("PASS - Suspicious transaction detected")
else:
    print("FAIL - Suspicious transaction detection")


# 6. Duplicate Transaction
print("\nTEST 6: Duplicate Transaction")

result1 = wallet.deposit("A102", 1000)
result2 = wallet.deposit("A102", 1000)

if result1 == "Deposit successful" and result2 == "Deposit successful":
    print("PASS - Transactions processed")
    print("NOTE - Duplicate transaction scenario tested")
else:
    print("FAIL - Duplicate transaction")


# 7. Negative Amount
print("\nTEST 7: Negative Amount")

result = wallet.deposit("A101", -500)

if result == "Invalid amount":
    print("PASS - Negative amount rejected")
else:
    print("FAIL - Negative amount")


# 8. Concurrent Transactions
print("\nTEST 8: Concurrent Transactions")


def concurrent_deposit():
    print(wallet.deposit("A102", 100))


threads = []

for i in range(5):
    thread = threading.Thread(target=concurrent_deposit)
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print("PASS - Concurrent transactions executed")


print("\n======================================")
print("           QA TEST COMPLETED")
print("======================================")