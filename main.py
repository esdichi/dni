dni = input("Introduce tu DNI (8 números y letra): ").upper().replace("-", "").replace(" ", "")

if len(dni) == 9:
    numero = int(dni[:8])
    letra_introducida = dni[8]
    
    letras_control = "TRWAGMYFPDXBNJZSQVHLCKE"
    letra_correcta = letras_control[numero % 23]

    if letra_introducida == letra_correcta:
        print(f"✅ El DNI {dni} es MATEMÁTICAMENTE VÁLIDO.")
    else:
        print(f"❌ Letra incorrecta. Para el número {numero} la letra debería ser {letra_correcta}.")
else:
    print("❌ Formato no válido. Introduce 8 números y 1 letra.")
