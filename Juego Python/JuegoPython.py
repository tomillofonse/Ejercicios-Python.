preguntas_trivia = [
    "1. ¿Cuál es la capital de Colombia?",
    "2. ¿Qué animal es el símbolo de la selección de Colombia?",
    "3. ¿Cuál es el río más largo de Colombia?",
    "4. ¿Qué cantante canta 'La Bicicleta' junto a Carlos Vives?",
    "5. ¿En qué año se creó YouTube?",
    "6. ¿Cuál es el planeta más cercano al Sol?",
    "7. ¿Qué lenguaje se usa para dar estilo a las páginas web?",
    "8. ¿Cuántos jugadores hay en un equipo de fútbol en la cancha?",
    "9. ¿Quién pintó la Mona Lisa?",
    "10. ¿Qué significa 'www' en una página web?"
]

alternativas = [
    ["A) Medellín", "B) Cali", "C) Bogotá", "D) Barranquilla"],
    ["A) El Cóndor", "B) El Jaguar", "C) El Gallo", "D) El Tigre"],
    ["A) Río Cauca", "B) Río Magdalena", "C) Río Atrato", "D) Río Putumayo"],
    ["A) Maluma", "B) J Balvin", "C) Shakira", "D) Karol G"],
    ["A) 2003", "B) 2005", "C) 2007", "D) 2010"],
    ["A) Venus", "B) Marte", "C) Mercurio", "D) Júpiter"],
    ["A) Python", "B) HTML", "C) CSS", "D) Java"],
    ["A) 9", "B) 10", "C) 11", "D) 12"],
    ["A) Van Gogh", "B) Picasso", "C) Da Vinci", "D) Botero"],
    ["A) World Wide Web", "B) Web World Wide", "C) Wide World Web", "D) World Web Wide"]
]

correctas = ["C", "A", "B", "C", "B", "C", "C", "C", "C", "A"]

dinero = [
    50000,
    120000,
    300000,
    750000,
    1500000,
    3000000,
    6000000,
    12000000,
    25000000,
    50000000
]

premio_mayor = dinero[0]
premio_menor = dinero[0]
total_premios = 0
cantidad_preguntas = 0

for i in range(len(preguntas_trivia)):
    cantidad_preguntas = cantidad_preguntas + 1

for i in range(len(dinero)):
    total_premios = total_premios + dinero[i]
    if dinero[i] > premio_mayor:
        premio_mayor = dinero[i]
    if dinero[i] < premio_menor:
        premio_menor = dinero[i]

promedio_premio = total_premios // cantidad_preguntas

comodin_mitad = True
comodin_publico = True
dinero_ganado = 0
dinero_seguro = 0
aciertos = []

print("==============================================")
print("      BIENVENIDO A TRIVIA MILLONARIA          ")
print("==============================================")
print(f"Tenemos {cantidad_preguntas} preguntas.")
print(f"Premio más pequeño: ${premio_menor:,}")
print(f"Premio mayor: ${premio_mayor:,}")
print(f"Si sumas todos los premios daría: ${total_premios:,}")
print(f"Premio promedio por pregunta: ${promedio_premio:,}")
print("==============================================")

nombre = input("¿Cómo te llamas, concursante?: ")
print(f"\n¡Vamos con toda, {nombre}! Responde con A, B, C o D.")

salio = False

for i in range(len(preguntas_trivia)):
    print(f"\n----------------------------------------------")
    print(f"Pregunta {i + 1} / {len(preguntas_trivia)} | Si aciertas ganas: ${dinero[i]:,}")
    print(f"Llevas acumulado: ${dinero_ganado:,}")
    print(f"----------------------------------------------")
    print(preguntas_trivia[i])

    visibles = [alternativas[i][0], alternativas[i][1], alternativas[i][2], alternativas[i][3]]

    while True:
        for j in range(len(visibles)):
            if visibles[j] != "":
                print("  ", visibles[j])

        print("\nAyudas disponibles:")
        if comodin_mitad:
            print("  [1] 50/50 (borra dos respuestas malas)")
        else:
            print("  [1] 50/50 (ya la usaste)")

        if comodin_publico:
            print("  [2] Preguntarle al público")
        else:
            print("  [2] Preguntarle al público (ya lo usaste)")

        eleccion = input("\nTu respuesta (A, B, C, D) o ayuda (1, 2): ").strip().upper()

        match eleccion:
            case "1":
                if comodin_mitad:
                    comodin_mitad = False
                    quitadas = 0
                    for j in range(len(visibles)):
                        letra = visibles[j][0]
                        if letra != correctas[i] and quitadas < 2:
                            visibles[j] = ""
                            quitadas = quitadas + 1
                    print("\n-> ¡50/50 activado! Quedaron solo 2 opciones.")
                else:
                    print("\n-> Ya gastaste el 50/50.")

            case "2":
                if comodin_publico:
                    comodin_publico = False
                    print("\n-> El público está votando...")
                    for j in range(len(visibles)):
                        if visibles[j] != "" and visibles[j][0] == correctas[i]:
                            print(f"   El público dice: 'La mayoría cree que es {visibles[j]}'.")
                            break
                else:
                    print("\n-> Ya le preguntaste al público.")

            case "A" | "B" | "C" | "D":
                pos = -1
                if eleccion == "A":
                    pos = 0
                elif eleccion == "B":
                    pos = 1
                elif eleccion == "C":
                    pos = 2
                elif eleccion == "D":
                    pos = 3

                if visibles[pos] == "":
                    print("\n-> Esa la borró el 50/50, elige otra.")
                else:
                    break

            case _:
                print("\n-> Eso no vale. Pon A, B, C, D, 1 o 2.")

    if eleccion == correctas[i]:
        dinero_ganado = dinero[i]
        aciertos.append(1)
        print(f"\n¡BIEN! Ya tienes ${dinero_ganado:,}.")
        if i == 4:
            dinero_seguro = dinero_ganado
            print(f"*** ¡Llegaste al nivel seguro de ${dinero_seguro:,}! ***")
    else:
        aciertos.append(0)
        print(f"\n¡NOOO! La correcta era {correctas[i]}.")
        salio = True
        break

total_aciertos = 0
for i in range(len(aciertos)):
    total_aciertos = total_aciertos + aciertos[i]

total_fallos = 0
for i in range(len(aciertos)):
    if aciertos[i] == 0:
        total_fallos = total_fallos + 1

mejor_premio = dinero_ganado
if dinero_seguro > mejor_premio:
    mejor_premio = dinero_seguro

print("\n==============================================")
if not salio:
    print(f"¡ERES EL GANADOR, {nombre}! Te llevas: ${dinero_ganado:,}")
else:
    print(f"Se acabó el juego, {nombre}. Te vas con: ${dinero_seguro:,}")
print("----------------------------------------------")
print("RESUMEN DEL JUEGO:")
print(f"Aciertos: {total_aciertos} de {len(aciertos)} preguntas jugadas")
print(f"Fallos: {total_fallos}")
print(f"Mejor premio que aseguraste: ${mejor_premio:,}")
print("==============================================")