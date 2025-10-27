import random
import time

# =======================================
# DATOS DEL JUEGO
# =======================================
personajes = ["Dr. Silva", "Sra. Blanc", "Sr. Rojo", "Sra. Verde", "Coronel Azul"]
armas = ["Cuchillo", "Pistola", "Veneno", "Candelabro", "Cuerda"]
locaciones = ["Biblioteca", "Cocina", "Jardín", "Sala principal", "Habitación del huésped"]

# Casos predefinidos (culpable, arma, lugar, historia, pistas)
casos = [
    ("Dr. Silva", "Cuchillo", "Biblioteca",
     "El Dr. Silva fue hallado en la biblioteca, cubierto de sangre. Usó un cuchillo para ocultar sus secretos médicos.",
     [
         "Se encontró una bata blanca con manchas de sangre cerca del escritorio.",
         "La herida fue limpia y precisa, como si la hubiera hecho alguien con conocimientos anatómicos.",
         "En la biblioteca había olor a desinfectante y libros sobre anatomía abiertos."
     ]),
    ("Sra. Blanc", "Pistola", "Cocina",
     "La Sra. Blanc fue vista en la cocina poco después del crimen. La pistola fue su arma.",
     [
         "Un olor a pólvora impregnaba el aire, aunque nadie escuchó un disparo.",
         "En la cocina había un delantal con rastros de aceite... y pólvora.",
         "Se encontraron casquillos en el suelo junto a utensilios de cocina."
     ]),
    ("Sr. Rojo", "Veneno", "Jardín",
     "El Sr. Rojo envenenó a su socio en el jardín. La avaricia lo llevó al crimen.",
     [
         "Sobre la mesa del jardín había una copa de vino sin terminar.",
         "En las manos de la víctima había tierra y restos de hojas, como si hubiera intentado levantarse.",
         "El laboratorio encontró trazas de una sustancia tóxica de origen vegetal."
     ]),
    ("Sra. Verde", "Candelabro", "Sala principal",
     "La Sra. Verde golpeó a su víctima con un candelabro en la sala principal. Fue un arranque de ira.",
     [
         "Un candelabro estaba fuera de lugar, con una vela rota y metal doblado.",
         "El suelo tenía marcas de zapato femenino junto al cuerpo.",
         "El crimen ocurrió bajo una gran lámpara, entre sombras y enojo."
     ]),
    ("Coronel Azul", "Cuerda", "Habitación del huésped",
     "El Coronel Azul estranguló a su rival con una cuerda en la habitación del huésped.",
     [
         "El cuarto estaba perfectamente ordenado... salvo por las marcas en el cuello de la víctima.",
         "Una cuerda de entrenamiento militar estaba sobre la cama, cuidadosamente enrollada.",
         "El asesino actuó en silencio. No hubo señales de lucha."
     ])
]

# =======================================
# SELECCIÓN ALEATORIA DEL CASO
# =======================================
culpable, arma, lugar, historia, pistas = random.choice(casos)

print("🕵️‍♂️ BIENVENIDO AL CLUE - VERSIÓN EXPERTA (con pistas)")
print("=======================================================")
print("Se ha cometido un crimen misterioso...")
print("Tu misión es descubrir:")
print(" - Quién fue el culpable")
print(" - Qué arma usó")
print(" - En qué lugar ocurrió\n")

time.sleep(1)
print("Personajes:", ", ".join(personajes))
print("Armas:", ", ".join(armas))
print("Lugares:", ", ".join(locaciones))

time.sleep(1.5)
print("\nComencemos la investigación...")

# =======================================
# FASE DE PISTAS
# =======================================
print("\n¿Deseas obtener pistas? (Sí/No)")
respuesta = input("👉 ").strip().lower()

if respuesta == "si":
    print("\nRecuerda: tendrás solo 3 pistas... úsalas sabiamente.")
    for i, pista in enumerate(pistas, start=1):
        input(f"\nPresiona ENTER para revelar la pista #{i}...")
        print(f"🧩 Pista #{i}: {pista}")
        time.sleep(1.2)
    print("\nFin de las pistas. ¡Haz tu deducción!")
else:
    print("\nHas decidido confiar en tu intuición. ¡Buena suerte detective!")

# =======================================
# PREGUNTAS AL JUGADOR
# =======================================
print("\n------------------------------------------")
intento_culpable = input("👤 ¿Quién crees que fue el culpable? ").strip().title()
intento_arma = input("🔪 ¿Qué arma usó? ").strip().title()
intento_lugar = input("🏠 ¿Dónde ocurrió el crimen? ").strip().title()

print("\nAnalizando tus respuestas...\n")
time.sleep(1.5)

# =======================================
# VERIFICACIÓN DE RESPUESTAS
# =======================================
aciertos = 0

if intento_culpable == culpable:
    print("✅ Adivinaste correctamente al culpable.")
    aciertos += 1
else:
    print(f"❌ El culpable no fue {intento_culpable}.")

if intento_arma == arma:
    print("✅ Adivinaste el arma.")
    aciertos += 1
else:
    print(f"❌ El arma no fue {intento_arma}.")

if intento_lugar == lugar:
    print("✅ Adivinaste el lugar.")
    aciertos += 1
else:
    print(f"❌ El crimen no ocurrió en {intento_lugar}.")

# =======================================
# RESULTADO FINAL
# =======================================
print("\n===========================================")
if aciertos == 3:
    print("🎉 ¡Excelente trabajo, detective! Has resuelto el caso completamente.")
else:
    print(f"🕵️‍♀️ Lograste {aciertos}/3 aciertos. Aquí está la verdad del caso:\n")

time.sleep(2)
print(f"📖 Historia real:\n{historia}")
print("===========================================")
