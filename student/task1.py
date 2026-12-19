import pandas as pd
import os
from brigith.data import data

file = "students.xlsx"

if not os.path.exists(file):
    df = pd.DataFrame(data)
    df.to_excel(file, index=False)
def view():

    df = pd.read_excel(file)

    print("\n1. View All")
    print("2. View Single")
    print("3. Back")

    ch = input("Enter Choice: ")

    if ch == "1":
        print(df.to_string(index=False))

    elif ch == "2":

        sid = int(input("Enter ID: "))

        result = df[df["ID"] == sid]

        if not result.empty:
            print(result.to_string(index=False))
        else:
            print("ID Not Found!")

    elif ch == "3":
        return

    else:
        print("Invalid Choice!")


# INSERT
def insert():

    df = pd.read_excel(file)

    sid = int(input("Enter ID: "))

    if sid in df["ID"].values:
        print("ID Already Exists!")
        return

    name = input("Enter Name: ")
    dept = input("Enter Department: ")
    age = int(input("Enter Age: "))

    new = pd.DataFrame([{
        "ID": sid,
        "Name": name,
        "Department": dept,
        "Age": age
    }])

    df = pd.concat([df, new], ignore_index=True)

    df.to_excel(file, index=False)

    print("Inserted Successfully!")


# DELETE
def delete():

    df = pd.read_excel(file)

    sid = int(input("Enter ID to Delete: "))

    if sid not in df["ID"].values:
        print("ID Not Found!")
        return

    df = df[df["ID"] != sid]

    df.to_excel(file, index=False)

    print("Deleted Successfully!")


# UPDATE
def update():

    df = pd.read_excel(file)

    sid = int(input("Enter ID to Update: "))

    if sid not in df["ID"].values:
        print("ID Not Found!")
        return

    print("\n1. Update Name")
    print("2. Update Department")
    print("3. Update Age")

    ch = input("Enter Choice: ")

    if ch == "1":

        name = input("Enter New Name: ")
        df.loc[df["ID"] == sid, "Name"] = name

        print("Name Updated Successfully!")

    elif ch == "2":

        dept = input("Enter New Department: ")
        df.loc[df["ID"] == sid, "Department"] = dept

        print("Department Updated Successfully!")

    elif ch == "3":

        age = int(input("Enter New Age: "))
        df.loc[df["ID"] == sid, "Age"] = age

        print("Age Updated Successfully!")

    else:
        print("Invalid Choice!")
        return

    df.to_excel(file, index=False)


# MAIN MENU
while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. View")
    print("2. Insert")
    print("3. Delete")
    print("4. Update")
    print("5. Exit")

    ch = input("Enter Choice: ")

    if ch == "1":
        view()

    elif ch == "2":
        insert()

    elif ch == "3":
        delete()

    elif ch == "4":
        update()

    elif ch == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
