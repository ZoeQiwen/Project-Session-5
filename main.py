import random

huruf = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z','A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','X','Y','Z']
angka = ['0','1','2','3','4','5','6','7','8','9']
simbol = ['!''@','#','$','%','^','&','*',]
print("selamat datang di pembuat kata sandi pypasword")
jumblah_huruf = int (input('berapa banyak huruf yang ingin kamu maksukan ke dalam kata sandi'))
jumblah_angka = int (input('berapa banyak angka yang ingin kamu maksukan ke dalam kata sandi'))
jumblah_simbol = int (input('berapa banyak simbol yang ingin kamu maksukan ke dalam kata sandi'))

# pasword = ""
# for huruf_baru in range(1,jumblah_huruf +1):
#     pasword += random.choice(huruf)
# for angka_baru in range(1,jumblah_angka +1):
#     pasword += random.choice(angka)
# for simbol_baru in range(1,jumblah_simbol +1):
#     pasword += random.choice(simbol)
# print(pasword)
password = []
for huruf_baru in range(1,jumblah_huruf +1):
    password += random.choice(huruf)
for angka_baru in range(1,jumblah_angka +1):
    password += random.choice(angka)
for simbol_baru in range(1,jumblah_simbol +1):
    password += random.choice(simbol)
print(password)
random.shuffle(password)
print(password)
new_password=''
for character in password:
    new_password+=character
print(f'your password is:{new_password}')
