# fail andmete lugemiseks ja salvestamiseks

import json # võimaldab lugeda ja salvestada json-failile
import os # võimaldab asendada vana faili uuega
import shutil # võimaldab teha failist varukoopia
from pathlib import Path # aitab määrata failide asukohti
from tkinter import messagebox # näitab kasutajale veateateid

# leiame kausta, kus see programmifail asub
kaust = Path(__file__).parent
# määrame faili, kuhu salvestame õppeained ja ülesanded
andmefail = kaust / 'andmed.json'

def laadi_andmed(): # loeb salvestatud andmed failist
    
    if not andmefail.exists():  #kui faili veel ei ole, tagastame tühja sõnastiku
        return {}
    
    try:
        with open(andmefail, 'r', encoding='utf-8') as fail:
            andmed = json.load(fail)
            
            if not isinstance(andmed, dict):  # kontrollime, kas failis on sõnastik
                raise ValueError('Andmefail ei sisalda sõnastikku.')
            
            # käime läbi kõik õppeained ja nende ülesanded
            for aine, ülesanded in andmed.items(): # käime läbi kõik õppeained ja nende ülesanded
                # õppeaine nimi peab olema sõne ja ülesanded peavad olema järjendis
                if not isinstance(aine, str) or not isinstance(ülesanded, list):
                    raise ValueError('Õppeainete andmed on vigased.')
                
                # kontrollime iga ülesande andmeid
                for ülesanne in ülesanded:
                    # iga ülesanne peab olema sõnastik ja ülesande nimi peab olema sõne
                    if not isinstance(ülesanne, dict) or not isinstance(ülesanne.get('nimi'), str):
                        raise ValueError('Ülesande andmed on vigased.')
                    
                    # kui ülesandel puudub tehtud-väärtus, määrame selle väärtuseks False
                    if 'tehtud' not in ülesanne:
                        ülesanne['tehtud'] = False
                        
            # tagastame kõik loetud andmed            
            return andmed
        
    # kui faili lugemisel või kontrollimisel tekib viga
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError):
            
            # näitame kasutajale veateadet
            messagebox.showerror(
                'Bloomie',
                'Faili andmed.json ei õnnestunud lugeda.\n'
                'Vana fail jäi muutmata. Palun kontrolli seda.'
                )
            
            raise SystemExit('Andmefaili lugemine ebaõnnestus.')   # lõpetame programmi, et vanad andmed ei kaoks
        
        
def salvesta_andmed(ained): # salvestab õppeained ja ülesanded faili
    
    try:
        # määrame varukoopia faili asukoha
        varukoopia = kaust / 'andmed.backup.json'
        
        if andmefail.exists() and not varukoopia.exists():     #kui andmefail on olemas, aga varukoopiat ei ole, teeme olemasolevast failist varukoopia
            shutil.copy2(andmefail, varukoopia)
            
        ajutine_fail = kaust / 'andmed.tmp'  # määrame ajutise faili asukoha
        
        with open(ajutine_fail, 'w', encoding='utf-8') as fail:     #kõigepealt salvestame andmed ajutisse faili
            json.dump(ained, fail, ensure_ascii=False, indent=4)
            
        os.replace(ajutine_fail, andmefail)  #asendame vana andmefaili uue failiga
        
        
    except (OSError, TypeError) as viga:    # kui salvestamisel tekib viga
        messagebox.showerror(      #näitame kasutajale, mis läks valesti
            'Bloomie',
            f'Salvestamine ebaõnnestus:\n{viga}'
            )