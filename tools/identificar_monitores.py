import ctypes
import json
import sys
from typing import List, Dict, Any

# Estruturas da API do Windows para obter info real dos monitores
user32 = ctypes.windll.user32

class RECT(ctypes.Structure):
    _fields_ = [
        ("left", ctypes.c_long),
        ("top", ctypes.c_long),
        ("right", ctypes.c_long),
        ("bottom", ctypes.c_long)
    ]

class MONITORINFOEX(ctypes.Structure):
    _fields_ = [
        ("cbSize", ctypes.c_long),
        ("rcMonitor", RECT),
        ("rcWork", RECT),
        ("dwFlags", ctypes.c_long),
        ("szDevice", ctypes.c_char * 32)
    ]

def listar_monitores() -> List[Dict[str, Any]]:
    monitores = []
    
    def callback(hMonitor, hdcMonitor, lprcMonitor, dwData):
        info = MONITORINFOEX()
        info.cbSize = ctypes.sizeof(MONITORINFOEX)
        
        if user32.GetMonitorInfoA(hMonitor, ctypes.byref(info)):
            r = info.rcMonitor
            largura = r.right - r.left
            altura = r.bottom - r.top
            
            is_primary = (info.dwFlags & 1) != 0
            
            monitores.append({
                "id": len(monitores), # Índice 0, 1, 2...
                "nome": info.szDevice.decode("utf-8"),
                "resolucao": f"{largura}x{altura}",
                "posicao": {"x": r.left, "y": r.top},
                "principal": is_primary,
                "largura": largura,
                "altura": altura
            })
        return True

    MONITORENUMPROC = ctypes.WINFUNCTYPE(ctypes.c_int, ctypes.c_ulong, ctypes.c_ulong, ctypes.POINTER(RECT), ctypes.c_double)
    user32.EnumDisplayMonitors(0, 0, MONITORENUMPROC(callback), 0)
    
    return monitores

def main():
    print("\n🖥️  IDENTIFICADOR DE MONITORES 🖥️")
    print("-----------------------------------")
    
    try:
        lista = listar_monitores()
        
        for m in lista:
            status = " (PRINCIPAL)" if m["principal"] else ""
            print(f"\n[Monitor {m['id']}]{status}")
            print(f"  Resolução: {m['resolucao']}")
            print(f"  Posição:   X={m['posicao']['x']}, Y={m['posicao']['y']}")
            
        print("\n-----------------------------------")
        print("Qual monitor você quer que o robô use?")
        escolha = input("Digite o número do ID (ex: 0 ou 1): ")
        
        if escolha.isdigit() and 0 <= int(escolha) < len(lista):
            selecionado = lista[int(escolha)]
            
            config = {
                "monitor_selecionado": {
                    "id": selecionado["id"],
                    "offset_x": selecionado["posicao"]["x"],
                    "offset_y": selecionado["posicao"]["y"],
                    "largura": selecionado["largura"],
                    "altura": selecionado["altura"]
                }
            }
            
            with open("config_monitores.json", "w") as f:
                json.dump(config, f, indent=4)
                
            print(f"\n✅ Configuração salva em 'config_monitores.json'!")
            print(f"O robô agora vai focar no monitor {selecionado['id']}.")
            
        else:
            print("❌ Opção inválida.")
            
    except Exception as e:
        print(f"Erro ao listar monitores: {e}")

if __name__ == "__main__":
    main()
