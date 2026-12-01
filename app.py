import json
import random
import string
from pathlib import Path

import streamlit as st

database = Path(__file__).parent / 'data.json'


def load():
    if database.exists():
        with open(database) as fs:
            return json.loads(fs.read())
    return []


def save(data):
    with open(database, 'w') as fs:
        fs.write(json.dumps(data))


def findUser(data, account, pin):
    userdata = [i for i in data if i['accountNumber'] == account and str(i['pin']) == pin]
    if userdata == []:
        return None
    return userdata[0]


data = load()

st.title("Bank Management System")

choice = st.sidebar.radio("Menu", [
    "Create Account",
    "Deposit Money",
    "Withdraw Money",
    "Check Balance",
    "Update Account",
    "Delete Account",
])

st.header(choice)

if choice == "Create Account":
    name = st.text_input("Name")
    age = st.number_input("Age", min_value=0, step=1)
    email = st.text_input("Email")
    pin = st.text_input("Pin", type="password")

    if st.button("Create Account"):
        if age < 18:
            st.error("You are less than 18 years, cannot open account")
        elif len(pin) <= 4 or not pin.isdigit():
            st.error("Pin must be digits and longer than 4")
        else:
            info = {
                "name": name,
                "age": int(age),
                "email": email,
                "pin": int(pin),
                "accountNumber": "".join(random.choices(string.digits, k=10)),
                "balance": 0
            }
            data.append(info)
            save(data)
            st.success("Account has been created successfully")
            st.info(f"Please note down your account number: {info['accountNumber']}")

else:
    account = st.text_input("Account Number")
    pin = st.text_input("Pin", type="password")

    if choice == "Deposit Money":
        amount = st.number_input("Amount", min_value=0, step=100)
        if st.button("Deposit"):
            user = findUser(data, account, pin)
            if user is None:
                st.error("Sorry Account not found")
            elif amount == 0 or amount > 200000:
                st.error("Sorry limit reached or you have entered invalid amount")
            else:
                user['balance'] += int(amount)
                save(data)
                st.success(f"Amount deposited. New balance: {user['balance']}")

    if choice == "Withdraw Money":
        amount = st.number_input("Amount", min_value=0, step=100)
        if st.button("Withdraw"):
            user = findUser(data, account, pin)
            if user is None:
                st.error("Sorry Account not found")
            elif amount == 0:
                st.error("Invalid amount entered")
            elif amount > user['balance']:
                st.error("Sorry! Insufficient Balance")
            else:
                user['balance'] -= int(amount)
                save(data)
                st.success(f"Amount withdrawn. New balance: {user['balance']}")

    if choice == "Check Balance":
        if st.button("Check"):
            user = findUser(data, account, pin)
            if user is None:
                st.error("Sorry Account not found")
            else:
                st.success(f"Your account balance is: {user['balance']}")

    if choice == "Update Account":
        st.caption("Leave a field empty to keep the old value")
        name = st.text_input("New Name")
        email = st.text_input("New Email")
        newpin = st.text_input("New Pin", type="password")
        if st.button("Update"):
            user = findUser(data, account, pin)
            if user is None:
                st.error("Sorry Account not found")
            else:
                if name != "":
                    user['name'] = name
                if email != "":
                    user['email'] = email
                if newpin != "":
                    user['pin'] = int(newpin)
                save(data)
                st.success("Account updated successfully")

    if choice == "Delete Account":
        confirm = st.checkbox("Yes, I want to delete my account")
        if st.button("Delete"):
            user = findUser(data, account, pin)
            if user is None:
                st.error("Sorry Account not found")
            elif not confirm:
                st.warning("Please tick the checkbox to confirm")
            else:
                data.remove(user)
                save(data)
                st.success("Account deleted successfully")
