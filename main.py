original_text=input("Введите сообщение:")
print(original_text)
length_text=len(original_text)
print(length_text)
print(original_text[2])
print(original_text[-1])
print(original_text[:3])
print(original_text[-3:])
print("\u001b[34m")
print(f"{original_text}")
print("\u001b[0m")
color_star=int(input("Введите индекс начала покраски текста:"))
color_end=int(input("Введите индекс окончания покраски текса:"))
color_name=input("""Выберите цвет для покраски:
1.Cиний
2.красный
3.зелёный: """)
if color_name=="1":
    colorized_text=original_text[:color_star]+'\u001b[34m'+original_text[color_star:color_end]+'\u001b[0m'+original_text[color_end:]
    print(colorized_text)   
elif color_name=="2":
        colorized_text=original_text[:color_star]+'\u001b[31m'+original_text[color_star:color_end]+'\u001b[0m'+original_text[color_end:]
        print(colorized_text)   
elif color_name=="3":
            colorized_text=original_text[:color_star]+'\u001b[32m'+original_text[color_star:color_end]+'\u001b[0m'+original_text[color_end:]
            print(colorized_text)
else:
        print("Я ничего не понимаю....")
old_char=input("Введите символ, который вы хотите заменить:")
new_char=input("Введите символ, на который хотите заменить:")
modified_text=original_text.replace(old_char,new_char)
print(f"Текст после замены символов {modified_text}")
even_chars=modified_text[0::2]
odd_chars=modified_text[1::2]
print("Срез по четным символам:,even_chars")
print("Срез по нечетным символам:,odd_chars")
reversed_text=original_text[::-1]
print("Текст с изменённым порядком символов:",reversed_text)
middle_index=len(original_text)//2
swapped_text=original_text[middle_index:]+original_text[:middle_index]
print(f"Текст с заменой левой и правой части: {swapped_text}")