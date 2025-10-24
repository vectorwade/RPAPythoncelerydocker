from typing import Dict, Any

def parse_listing(raw) -> list[Dict[str, Any]]:
    # normalize os campos essenciais do portal
    return [
        {
            "id": str(item["id"]),
            "titulo": item.get("title"),
            "preco": item.get("price"),
        }
        for item in raw
    ]

def parse_detail(raw) -> Dict[str, Any]:
    return {
        "id": str(raw["id"]),
        "descricao": raw.get("description"),
        "categoria": raw.get("category"),
    }
