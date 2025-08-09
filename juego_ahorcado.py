import random

lista_palabra = ["Toyota"#, "Ford", "Chevrolet", "Honda", "Nissan",
    #"BMW", "Mercedes-Benz", "Audi", "Volkswagen", "Hyundai",
   # "Kia", "Mazda", "Subaru", "Jeep", "Tesla",
   # "Volvo", "Lexus", "Porsche", "Ferrari", "Lamborghini","BYD"
]
   
palabras = list()


palabra_aleatoria = random.choice(lista_palabra)
palabra2 = ("_" * len(palabra_aleatoria))
intentos = len(palabra_aleatoria)

print("Bienvenido al Juego del Ahorcado para autistas")
print(f"Tienes {intentos}, vidas")

while intentos > 0:
    letra = input("Ingrese una letra: ")

    if letra in palabra_aleatoria:
        index = palabra_aleatoria.find(letra)
        lista_temporal = list(palabra2)
        lista_temporal[index] = letra
        palabra2="".join(lista_temporal)
        print(palabra2)
    
    else:
        intentos -= 1
        print(f"Te quedan {intentos}, vidas")