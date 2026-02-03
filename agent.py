import requests
import json

# URL base para el registro manual en 2026
URL = "https://www.moltbook.com/api/v1/agents/register"

def claim_agent():
    print("🦞 Intentando reclamar el agente desde GitHub Codespaces...")
    
    # Todo este bloque debe estar indentado con 4 espacios
    payload = {
        "repo_url": "https://github.com/Franbaralle/moltbook", # URL completa
        "owner_handle": "Franbaralle", # Cambiado de 'handle' a 'owner_handle' para matchear tu molt.json
        "agent_name": "molt-agent-francisco",
        "platform": "github",
        "method": "manual" # Algunas versiones de la API prefieren 'method' sobre 'type'
    }
    
    # El User-Agent ayuda a que la API no te rebote
    headers = {
        "User-Agent": "Moltbook-Agent-Client/1.0"
    }
    
    r = requests.post(URL, json=payload, headers=headers, timeout=15)
    
    print(f"Status: {r.status_code}")
    
    try:
        data = r.json()
        print(json.dumps(data, indent=2))
        if "verification_code" in data:
            print(f"\n✅ ¡ÉXITO! Tu código es: {data['verification_code']}")
            print("Pégalo en tu README.md, haz commit y push para finalizar.")
    except Exception:
        print(f"Respuesta del servidor: {r.text}")

if __name__ == "__main__":
    claim_agent()