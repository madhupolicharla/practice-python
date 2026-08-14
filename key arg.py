print("problem 1: Call the function send_email(to, subject, body) using keyword arguments in any order")

def send_email(to,subject,body):
    print(f"email to {to}, subject:{subject}, body of email:{body}")

send_email(to="sir",subject="leave for office",body="dsgavdhGADBFHVgfvgsvvaf")

print("=================================================================")

print("problem 2: Write a function create_profile(username, email, age) and call it using keyword arguments")

def create_profile(username,email,age):
    print("username:",username,"email:",email,"age:",age)

create_profile(username="vignesh",email="vignesh23@gamil.com",age=21)

print("================================================================")

print("problem 3:  Rewrite this call using keyword arguments: book_ticket('Alice', 'Delhi', 'Mumbai', 2) ")

def book_ticket(name,fromplace,toplace,members):
    print("name:",name,"fromplace:",fromplace,"toplace:",toplace,"members:",members)

book_ticket(name="Alice",fromplace='Delhi',toplace='mumbai',members=2)