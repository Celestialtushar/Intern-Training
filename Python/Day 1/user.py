

class user:
    def __init__(self,name,email,age):
        self.__name = name
        self.set_email(email)
        self.set_age(age)

    def set_email(self,email):
        if '@' not in email or '.' not in email:  
            raise ValueError("Invalid")
        self.__email = email

    def set_age(self,age):
        if age <18 and age >120:
            raise ValueError("Invalid age")
        self.__age = age
        
    def get_email(self):
        return self.__email
    def get_age(self):
        return self.__age

user1 = user("alice", "alice@mail.com", 25) 
user1.set_email("invalid") 
user1.set_age(150) 
print(user1.get_email()) 
print(user1.get_age()) 


