meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            }
while True:
    word = input("Escribe una palabra que no entiendas (¡con mayúsculas!). Si desea agregar una palabra escriba -agregar- :")
    if word in meme_dict.keys():
    # ¿Qué debemos hacer si se encuentra la palabra?
        print(meme_dict[word])
    elif word == "agregar":
    # ¿Qué debemos hacer si se encuentra la palabra?
        add = input("Escribe una palabra que desea agregar (¡En mayusculas!):")
        add_1 = input("Agrega el significado de la palabra")
        meme_dict[add] = add_1
    else:
    # ¿Qué hacer si no se encuentra la palabra?
        print("error")
    
