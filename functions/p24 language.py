#8.language translator

def translate(word,lang):
    if word=="sun" and lang=="ml":
        print("സൂര്യൻ ")
    elif word=="sun" and lang=="fr":
        print("Soleil")
    else:
        print("translation not available")

translate("sun","fr")