# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 08:30:04 2026

@author: Mona Ghorbi
"""

#-----------Session 8 ----Taklif 1----سیستم مدیریت کیف پول دیجیتال-----------


def main ():
    initial_balance = 100000
    
    transaction_info = [
        { "transfer_amount": 30000, "transaction_fee":500},
        { "transfer_amount": 150000, "transaction_fee":600},
        { "transfer_amount": -50000, "transaction_fee":700},
        { "transfer_amount": 'abc', "transaction_fee":600},
        { "transfer_amount": 30000, "transaction_fee":600}
        ]
    for transaction  in transaction_info:
        print(f"Initial balance: {initial_balance}")
        print(f"Transfer amount: {transaction['transfer_amount']}")
        try:
            total_reduction, new_balance = transfer(initial_balance, transaction['transfer_amount'], transaction['transaction_fee'])
            print(f"Transaction fee: {transaction['transaction_fee']}")
            print(f"Total reduction: {total_reduction} ")
            print(f"Remaining balance: {new_balance} ")
        except (ValueError, TypeError) as error:
            print(f"Error: {error}")
        else:
            print("Transaction successful")
        finally:
            print("Operation Finished.")
            print("\n")
#-----------------------------------------------------------------------------            
    print(f"Initial balance: {initial_balance}")
    transfer_amount = 30000
    print(f"Transfer amount: {transfer_amount}")
    try:
        total_reduction, new_balance = transfer(initial_balance, transfer_amount)
        print("Transaction fee: 500")
        print(f"Total reduction: {total_reduction} ")
        print(f"Remaining balance: {new_balance} ")
    except (ValueError, TypeError) as error:
        print(f"Error: {error}")
    else:
        print("Transaction successful")
    finally:
        print("Operation Finished.")
        print("\n")
#------------------------------------------------------------------------------    
    print(f"Initial balance: {initial_balance}")
    deposit_amount = 200000
    print(f"Deposit amount: {deposit_amount}")
    try:
        new_balance = deposit(initial_balance, deposit_amount)
        print(f"Remaining balance: {new_balance}")
    except (ValueError, TypeError) as error:
        print(f"Error: {error}")
        print("\n")
    else:
        print("Transaction successful")
    finally:
        print("Operation Finished.")
        print("\n")
        

#------------------------------------------------------------------------------        
    print(f"Initial balance: {initial_balance}")
    withdraw_amount = 50000
    print(f"Withdraw amount: {withdraw_amount}")
    try:
        new_balance = withdraw(balance = initial_balance, amount = withdraw_amount)
        print(f"Remaining balance: {new_balance}")
    except (ValueError, TypeError) as error:
        print(f"Error: {error}")
        print("\n")
    else:
        print("Transaction successful")
    finally:
        print("Operation Finished.")
        print("\n")            
#------------------------------------------------------------------------------
def deposit(balance:float, amount:float):
    '''
    deposite function gets 'balance' and 'amount' as input arguments and
    add amount to balance, then return added balance as an output
    
    '''
    if isinstance(balance, str):
        raise TypeError ("Balance must be a number")
    if isinstance(amount, str):
        raise TypeError ("Amount must be a number")
    if amount <= 0:
        raise ValueError ("Amount can not be zero or less than zero")
    balance = balance + amount
    return balance


def withdraw(balance:float, amount:float):
    '''
    withdraw function gets 'balance' and 'amount' as input arguments and
    minus amount from balance, then return reduced balance as an output
    
    '''
    if isinstance(balance, str):
        raise TypeError ("Balance must be a number")
    if isinstance(amount, str):
        raise TypeError ("Amount must be a number")
    if amount <= 0:
        raise ValueError ("Amount can not be zero or less than zero")
    if amount > balance:
        raise ValueError ("Insufficient balance")
    balance = balance - amount
    return balance

def transfer(balance:float, amount:float, fee:float=500):
    '''
    transfer function gets 'balance', 'amount' and optional 'fee' as input arguments and
    subtracts amount and fee from balance, then return reduction amount and remaining balance as outputs
    
    '''
    if isinstance(balance, str):
        raise TypeError ("Balance must be a number")
    if isinstance(amount, str):
        raise TypeError ("Amount must be a number")
    if amount <= 0:
        raise ValueError ("Amount can not be zero or less than zero")
    reduction = amount + fee
    if reduction > balance:
        raise ValueError ("Insufficient balance")
    else:
        balance = balance - reduction
    return reduction, balance

main()