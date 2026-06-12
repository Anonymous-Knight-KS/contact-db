#krishiv

import sqlite3

conn=sqlite3.connect("contacts.db")
cursor=conn.cursor()
cursor.execute("""
create Table IF NOT EXISTS contacts (
contact_id integer primary key autoincrement,
name text not null unique,
phone_number integer not null,
email_id varchar(20),    
DOB date)
""") 
conn.commit()
#empty dictionary
contacts={}
# functions
def add_contact():
    name=input("enter your name")
    phone_number=input("enter your phone_number")
    email_id=input("enter your email id")
    DOB=input("enter your date of birth")
    contacts[name]={"phone_number":phone_number,"email_id":email_id,"DOB":DOB}
    try:
        cursor.execute("insert into contacts(name,phone_number,email_id,DOB) values(?,?,?,?)",(name,phone_number,email_id,DOB))
        conn.commit()
        print(f"✅ Contact '{name}' added successfully!\n")
    except sqlite3.IntegrityError:
        print("contacts with this list already exists\n")
        
def view_all_contact():
    if not contacts:
        print("no contact found")
    else:
        for name,info in contacts.items():
            print(f"Name:{name},Phone Number:{info['phone_number']},Email Id:{info['email_id']},Date of Birth:{info['DOB']}")
        print()
    

def search_contact():
    name=input("enter the name of the contact to be searched")
    if name in contacts:
        info=contacts[name]
        print(f"Name:{name}\n,Phone number:{info['phone_number']}\n,Email Id:{info['email_id']}\n,Date of Birth{info['DOB']}\n")
    else:
        print("contact not found")
def update_contact():
    name=input("enter the name of the contact whose name is to be updated")
    if name in contacts:
        phone_number=input("enter the new phone number ")
        email_id=input("enter the new email id ")
        DOB=input("enter the new Date of birth ")
        contacts[name]={"phone_number":phone_number,"email_id":email_id,"DOB":DOB}
        cursor.execute("update contacts set phone_number=?,email_id=?,DOB=? where name=? " ,(phone_number,email_id,DOB,name) )
        conn.commit()
        print("contact updated successfully")
    else:
        print("contact not found")
def delete_contact():
    name=input("enter the name of the contact ")
    if name in contacts:
        del contacts[name]
        cursor.execute('delete from contacts where name=?',(name,))
        conn.commit()
        print("contact successfully deleted")
    else:
        print("contact not found")
#while loop
while True:
    print("===== Contact Book Menu =====")
    print("1. add contact")
    print("2. view all contact")
    print("3. search contact")
    print("4. update contact")
    print("5. delete contact")
    print("6. Exit")
    choice=int(input("Enter a choice:"))
    if choice==1:
        add_contact()
    elif choice==2:
        view_all_contact()
    elif choice==3:
        search_contact()
    elif choice==4:
        update_contact()
    elif choice==5:
        delete_contact()
    elif choice==6:
        break
    else:
        print("enter a valid number")

conn.close()