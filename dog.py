age_hum = input("Введіть ваш вік: ")

try:
    int_age = int(age_hum)
    dog_age = int_age * 7
    print(f"Якби ви були б собакою, ваш вік був би : {dog_age}")

except ValueError:
    print("Введіть число")