# Agrega español (Argentina) antes de compilar.
import os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
def cambiar(archivo, viejo, nuevo):
    t = open(archivo, encoding="utf-8").read()
    if viejo not in t:
        raise SystemExit(f"No encontré en {archivo}: {viejo}")
    open(archivo, "w", encoding="utf-8").write(t.replace(viejo, nuevo))

U = "frontend/src/pages/UltronPage.tsx"
P = "frontend/src/components/PhoneSettings.tsx"

cambiar(U, "| 'pt-BR';", "| 'pt-BR' | 'es-AR';")
cambiar(U, "lang: 'en-IN',", "lang: 'es-AR',")
cambiar(U, "callMe: 'sir',", "callMe: 'señor',")
cambiar(U, """  const language =
    s.lang === 'pt-BR'""", """  const language =
    s.lang === 'es-AR'
      ? 'Always reply in simple spoken Spanish, whatever language the request is in. Say any fixed phrase from these rules in Spanish too.'
      : s.lang === 'pt-BR'""")
cambiar(U, "${s.lang === 'hi-IN' ? language :", "${s.lang === 'hi-IN' || s.lang === 'es-AR' ? language :")
cambiar(U, '<option value="pt-BR">', '<option value="es-AR">Español (Argentina)</option>\n                <option value="pt-BR">')
cambiar(P, "'pt-BR': 'Português (Brasil)',", "'pt-BR': 'Português (Brasil)',\n  'es-AR': 'Español (Argentina)',")

# Se instala aparte de la app oficial, sin borrarla.
cambiar("android/src-tauri/gen/android/app/build.gradle.kts",
        'getByName("debug") {', 'getByName("debug") {\n            applicationIdSuffix = ".es"')
print("Español agregado") 
cambiar("android/src-tauri/gen/android/app/src/main/java/com/ultron/phone/VoicePlugin.kt",
        "if (sex == male) 1f", "if (sex == null || sex == male) 1f")
