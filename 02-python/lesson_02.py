    number1 = float(input("İlk sayıyı giriniz:"))
    number2 = float(input("İkinci sayıyı giriniz: "))

    toplama = float(number1+number2)
    cikarma = float(number1-number2)
    carpma = float (number1*number2)



    print(toplama)
    print(cikarma)
    print(carpma)

    if number2 != 0:
        bolme = float (number1/number2)
        kalan = float (number1%number2)
        print(bolme)
        print(kalan)
    else:
        print("Sıfır paydada olamaz.")
        

    print(number1**number2)

    if number1>number2:
        print("İlk sayı daha büyüktür.")
    elif number2>number1:
        print("İkinci sayı daha büyüktür.")
    else:
        print("İki sayı birbirine eşittir.")
