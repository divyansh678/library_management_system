import mysql.connector as conn
mydb=conn.connect(host='localhost',user='root',password='pass12345',database="library")

def addbook():
    bname=input("enter book name\n")
    bcode=input("enter book code\n")
    bnumber=int(input("enter total book number\n"))
    subject=input("enter book subject\n")
    value=(bname,bcode,bnumber,subject)
    add_query="insert into book values(%s,%s,%s,%s)"
    db_cursor=mydb.cursor()
    db_cursor.execute(add_query,value)
    mydb.commit()
    print(">==============================================================<")
    print("                    book entered sucessfully                    ")
    print(">==============================================================<")
    print()
    menu()

def issuebook():
    stu_name=input("enter student name\n")
    ref_no=input("enter refrence number code\n")
    bcode=int(input("enter  book code\n"))
    issue=input("enter issue date\n")
    value=(stu_name,ref_no,bcode,issue)
    issue_query="insert into issue values(%s,%s,%s,%s)"
    db_cursor=mydb.cursor()
    db_cursor.execute(issue_query,value)
    mydb.commit()
    print(">==============================================================<")
    print("                    book issued sucessfully                    ")
    print(">==============================================================<")
    print(stu_name)
    book_update(bcode,-1)


def submitbook():
    stu_name=input("enter student name\n")
    ref_no=input("enter refrence number code\n")
    bcode=int(input("enter  book code\n"))
    submit=input("enter submit  date\n")
    value=(stu_name,ref_no,bcode,submit)
    submit_query="insert into issue values(%s,%s,%s,%s)"
    db_cursor=mydb.cursor()
    db_cursor.execute(submit_query,value)
    mydb.commit()
    print(">==============================================================<")
    print("                    book submit sucessfully by:-                   ")
    print(">==============================================================<")
    print(stu_name)
    book_update(bcode,1)

def deletebook():
    bcode=input("enter book code\n")
    delete_query="DELETE FROM BOOK WHERE bcode=%s"
    delete_value=(bcode,)
    db_cursor=mydb.cursor()
    db_cursor.execute(delete_query,delete_value)
    mydb.commit()
    print(">=================================================================<")
    print("book deleted sucessfully")
    menu()


def book_update(bcode,data_value):
   select_query="select bnumber from book where bcode=%s"
   value=(bcode,)
   db_cursor=mydb.cursor()
   db_cursor.execute(select_query,value) #output:-10
   result_value=db_cursor.fetchone()
   if result_value is None:   # <-- check if book exists
        print(f"No book found with code {bcode}")
        return
   else:
    final_result=result_value[0]+ data_value
    update_query="update book set bnumber=%s where bcode=%s"
    data=(final_result,bcode)
    db_cursor.execute(update_query,data)
    mydb.commit()
    menu()
 
def displaybook():
   bcode=input("enter book code\n")
   bname=input("enter book name\n")
   db_cursor=mydb.cursor()
   print(">==============================================================<")
   print()
   db_cursor.execute("select * from book where bcode=bcode")
   print()
   print(">==============================================================<")
   rows=db_cursor.fetchone()
   print(rows)
   menu()

   



def menu():
    print("                    LIBRARY MANAGEMENT SYSTEM              ")
    print(">==========================================================<")
    print(""" 
              1.ADD BOOK 
              2.ISSUE BOOK 
              3.SUBMIT BOOK 
              4.DELETE BOOK
              5.DISPLAY BOOKS""")
    print("----------------------------------------------------------------")
    choice=int(input("enter the choice by number\n"))
    if choice==1:
        addbook()
    elif choice==2:
     issuebook()
    elif choice==3:
     submitbook()
    elif choice==4:
     deletebook()
    elif choice==5:
     displaybook()
    else:
     print("invalid choice")
     menu()
  #checking password  






def pass_check():
        print(">==============================================================<")
        p = input("                   Enter password:                       \n ")
        if p == "pass12345":
            menu()
        else:
            print("Wrong password, try again.")


pass_check()

