import os
import google.generativeai as genai

# --- 1. CONFIGURACIÓN ---
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("❌ ERROR: No hay API KEY.")
    exit()

genai.configure(api_key=api_key)

# --- 2. AUTO-CONEXIÓN INTELIGENTE ---
print("🔌 Conectando al cerebro...")
modelo_final = None

try:
    # Preguntamos a la API qué modelos tienes disponibles
    print("🔍 Buscando modelos compatibles en tu cuenta...")
    for m in genai.list_models():
        # Buscamos cualquiera que sirva para generar texto (generateContent)
        if 'generateContent' in m.supported_generation_methods:
            modelo_final = m.name
            print(f"✅ Encontrado compatible: {modelo_final}")
            break # Nos quedamos con el primero que funcione
            
except Exception as e:
    print(f"⚠️ Error listando modelos: {e}")

# Si no encontró nada en la lista, usamos un fallback genérico
if not modelo_final:
    print("⚠️ No pude auto-detectar. Intentando con 'gemini-1.5-flash'...")
    modelo_final = 'gemini-1.5-flash'

print(f"🚀 INICIANDO SISTEMA CON: {modelo_final}")
model = genai.GenerativeModel(modelo_final)
chat = model.start_chat(history=[])

# --- 3. INTERFAZ ---
print("\n" + "="*40)
print("   🛡️  SENTINELA AI - AUDITOR DE CÓDIGO")
print("="*40)
print("INSTRUCCIONES: ")
print("1. Pega tu código.")
print("2. Presiona ENTER.")
print("3. Escribe 'FIN' y ENTER para analizar.")
print("-" * 40)

while True:
    print("\nEsperando código... (Escribe FIN para enviar)")
    buffer_lineas = []
    
    while True:
        try:
            linea = input()
            if linea.strip().upper() == 'FIN':
                break
            buffer_lineas.append(linea)
        except EOFError:
            break
    
    codigo_completo = "\n".join(buffer_lineas)
    
    if not codigo_completo.strip():
        continue

    if "SALIR" in codigo_completo.upper():
        print("Apagando...")
        break
    
    print("\n🔍 Analizando...")
    try:
        prompt = f"""
        Actúa como experto en Ciberseguridad y HPC.
        Audita este código:
        {codigo_completo}
        Busca vulnerabilidades y Race Conditions. Sé breve.
        """
        response = chat.send_message(prompt)
        print(f"\n📢 REPORTE:\n{'-'*20}\n{response.text}\n{'-'*20}")
        
    except Exception as e:
        print(f"❌ Error en la API: {e}")