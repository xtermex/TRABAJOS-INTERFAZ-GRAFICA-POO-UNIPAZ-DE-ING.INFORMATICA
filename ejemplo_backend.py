lista_resultados = []

def suma(texbox1,textbox2,label):
    global lista_resultados

    num1 = int(texbox1.get())
    num2 = int(textbox2.get())
    sum = num1+num2

    lista_resultados.append(sum)
    label.configure(text=str(sum))

def resta(texbox1,textbox2,label):
    global lista_resultados

    num1 = int(texbox1.get())
    num2 = int(textbox2.get())
    rest = num1-num2

    lista_resultados.append(rest)
    label.configure(text=str(rest))

def lista(label2):
    global lista_resultados

    resultado="\r".join(str(res) for res in lista_resultados)
    label2.configure(text=resultado)