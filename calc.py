

def check_balance(balance):
  return balance

def deposit(balance, amount):
  if amount > 0:
    return balance + amount
  return None

def withdraw(balance, amount):
  if amount > 0 and amount <= balance:
    return balance - amount
  return None