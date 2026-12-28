while True:
    meme_sozlugu = {
            "CORNY": "Garip ya da utandırıcı bir şey",
            "LMFAO": "Komik bir şeye verilen cevap",
            "ROFL": "bir şakaya karşılık cevap"
            "SHEESH": "onaylamak"
            "AGGRO": "agresifleşmek/sinirlenmek"
            }
    print("Sözlük: AGGRO, SHEESH, CORNY, LMFAO, ROFL")
    kelime = input("Anlamadığın bir kelime yaz: ")
    if kelime in meme_sozlugu.keys():
        print("CORNY: Garip ya da utandırıcı bir şey")
        print("LMFAO: Komik bir şeye verilen cevap")
        print("ROFL: bir şakaya karşılık cevap")
        print("SHEESH: onaylamamak")
        print("AGGRO: agresifleşmek/sinirlenmek")
    else:
        kullaniciCinsiyeti = input("cinsiyetin ne? ")
        if kullaniciCinsiyeti == "kadın" or "kız":
            print("ne diyon teyze")
        elif kullaniciCinsiyeti == "erkek":
            print("ne diyon dayı")
