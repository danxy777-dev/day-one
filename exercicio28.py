def validar_email(mail):
    if "@" in mail:
     return True
    else: 
       return False
print(validar_email("dan123as"))
print(validar_email("dan123as@gmail.com"))