import requests
import json

# URL base para el registro manual en 2026
URL = "https://www.moltbook.com/api/v1/agents/claim"

def claim_agent():
    print("🦞 Intentando reclamar el agente desde GitHub Codespaces...")
    
payload = {
        "repo": "Franbaralle/moltbook",
        "handle": "Franbaralle",
        "platform": "github",  # Especifica que el handle es de GitHub
        "agent_name": "molt-agent-francisco", # Debe coincidir con el de tu molt.json
        "type": "manual_claim"
    }
    
    # En Codespaces, el User-Agent es reconocido como un entorno de desarrollo seguro
    r = requests.post(URL, json=payload, timeout=15)
    
    print(f"Status: {r.status_code}")
    try:
        data = r.json()
        print(json.dumps(data, indent=2))
        if "verification_code" in data:
            print(f"\n✅ ¡ÉXITO! Tu código es: {data['verification_code']}")
            print("Pégalo en tu README.md y haz un commit para finalizar.")
    except:
        print(f"Respuesta: {r.text}")

if __name__ == "__main__":
    claim_agent()