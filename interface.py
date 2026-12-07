import json #impordime jsoni, et salvestada programmi andmeid faili
from pathlib import Path #impordime Pathi faili asukoha määramiseks

import tkinter as tk #impordime tkinteri, mis võimaldab luua graafilise kasutajaliidese, tk = edaspidi lühemaid käske

from tkinter import simpledialog # impordime simpledialogi, et küsida kasutajalt teksti eraldi aknas
from tkinter import ttk

aken = tk.Tk() #loome programmi peaakna, tk.Tk() loob uue akna ja salvestame selle muutujasse
aken.title("Bloomie") #pealkiri
aken.geometry("900x650") #akna suurus
aken.configure(bg="#F4F8EF") #tausta värv (hele roheline)

#Loome nuppude jaoks oma kujunduse
stiil = ttk.Style()

#kasutame teemat, mis võimaldab muuta nuppude värve
stiil.theme_use('clam')

#määrame peamise nupu välimuse
stiil.configure(
    'Bloomie.TButton',
    font=('Nunito', 15, 'bold'),
    background='#B7D7B5',
    foreground='#30573A',
    padding=(20, 12),
    borderwidth=0
    )

# määrame väljumisnupu välimuse
stiil.configure(
    'Välju.TButton',
    font=('Nunito', 14),
    background='#E7EDE4',
    foreground='#47694F',
    padding=(15, 8),
    borderwidth=0
    )



# Määrame faili asukoha programmi kaustas
andmefail = Path(__file__).with_name('andmed.json')

# funktsioon salvestatud andmete laadimiseks
def laadi_andmed():
    if andmefail.exists(): #kontrollime, kas andmefail on olemas
        # proovime lugeda andmeid JSON-failist
        try:
            with open(andmefail, 'r', encoding = 'utf-8') as fail:
                return json.load(fail)
            
        except (json.JSONDecodeError, OSError): # kui faili ei saa lugeda, tagastame tühja sõnastiku
            priint('Andmete laadimisel tekkis viga.')
            return {}
        
    return {} # kui faili veel ei ole, alustame tühja sõnastikuga

ained = laadi_andmed()


#funktsiooni õppeainete ja ülesannete salvestamiseks
def salvesta_andmed():
    # avame faili kirjutamiseks
    with open(andmefail, 'w', encoding='utf-8') as fail:
        
        json.dump(ained, fail, ensure_ascii=False, indent=4) # salvestame sõnastiku JSON-faili

def lisa_aine():
    # avame väikese akna, kus kasutaja saab sisestada õppeaine nime.
    # askstring () tagastab sisestatud teksti
    # kui kasutaja vajutab Cancel, tagastatakse None
    nimi = simpledialog.askstring(
        'Lisa õppeaine',
        'Sisesta õppeaine nimi: ',
        parent=aken
        )
    
    if nimi is None:
        return
    
    nimi = nimi.strip()
    
    if nimi == "":
        return
    
    for aine in ained:
        if aine.casefold() == nimi.casefold():
            print("See aine on juba olemas.") #tegime, et sama aine, mis on sisestatud erinevalt moodi ei korduks (nt MMP = mmp)
            return
    
    ained[nimi] = [] # lisame uue õppeaine sõnastikku
    
    salvesta_andmed() # salvestame uue õppeaine faili
            
    näita_aineid()
    print('Lisatud õppeaine:', nimi)
            

def lisa_ülesanne(aine, uus_aken):
    nimi = simpledialog.askstring( #avame väikese akna ülesande nime sisestamiseks
        "Lisa ülesanne",
        "Sisesta ülesande nimi:",
        parent=uus_aken
        )
    
    if nimi is None: #kui kasutaja vajutab Cancel, lõpetame funktsiooni
        return
    
    nimi = nimi.strip() #eemaldame nime algusest ja lõpust tühikud
    
    if nimi == "": #kui kasutaja ei sisestanud midagi, lõpetame funktsiooni
        return
    
    ülesanne = { #loome uue ülesande sõnnastikuna
        "nimi": nimi,
        "tehtud": False
        }
    
    ained[aine].append(ülesanne) #lisame ülesande valitud õppeaine järjendisse
    salvesta_andmed() # salvestame uue ülesande faili
    
    näita_aineid() #uuendame õppeainete kaarte peaaknas
    uus_aken.destroy() #sulgeme vana ülesannete akna
    ava_ülesanded(aine) #avame sama õppeaine akna uuesti uuendatud andmetega


def muuda_olekut(aine, indeks, muutuja): # muudame ülesande tehtud või tegemata olekut
    
    ained[aine][indeks]['tehtud'] = bool(muutuja.get())  #salvestame märkeruudu väärtuse ülesande juurde
    salvesta_andmed() # salvestame ülesande uue oleku
    
    näita_aineid() # uuendame õppeainete edenemist peaaknas



def ava_ülesanded(aine): #funktsioon valitud õppeaine ülesannete kuvamiseks
    
    uus_aken = tk.Toplevel(aken) #loome uue akna valitud õppeaine jaoks
    
    uus_aken.title(aine) #pealkiri
    uus_aken.geometry("400x350") #suurus
    uus_aken.configure(bg="#F4F8EF")
    
    pealkiri = tk.Label( #kuvame õppeaine nime akna ülaosas
        uus_aken,
        text=aine,
        font=("Sour Gummy", 28),
        bg="#F4F8EF",
        fg="#47694F"
        )
    pealkiri.pack(pady=25)
    
    if len(ained[aine]) == 0: #kontrollime, kas õppeainel on ülesandeid
        
        teade = tk.Label( #kui ülesandeid ei ole, näitame vastavat teadet
            uus_aken,
            text="Ülesandeid veel ei ole.",
            font=("Nunito", 14),
            bg="#F4F8EF",
            fg="#879A86"
            )
        teade.pack(pady=20)
    
    else:
        # käime läbi kõik valitud õppeaine ülesanded
        for indeks, ülesanne in enumerate(ained[aine]):
            muutuja = tk.IntVar(value = int(ülesanne['tehtud']))       #loome muutuja märkeruudu oleku hoidmiseks
            
            märkeruut = tk.Checkbutton(     #loome märkeruudu iga ülesande jaoks
                uus_aken,
                text=ülesanne['nimi'],
                variable=muutuja,
                font=('Nunito', 14),
                bg='#F4F8EF',
                fg='#47694F',
                activebackground='#F4F8EF',
                command=lambda i=indeks, m=muutuja: muuda_olekut(aine, i, m)
                )
                
            märkeruut.pack(anchor='w', padx=35, pady=5)      #paigutame märkeruudu aknasse
                
    
    lisa_nupp = ttk.Button( #nupp ülesannete lisamiseks
        uus_aken,
        text="Lisa ülesanne",
        style="Bloomie.TButton",
        command=lambda: lisa_ülesanne(aine, uus_aken)
        )
    lisa_nupp.pack(pady=10) #paigutame nupu ülesannete aknasse
    
    sulge_nupp = ttk.Button(
        uus_aken,
        text="Sulge",
        style="Välju.TButton",
        command=uus_aken.destroy
        )
    sulge_nupp.pack(pady=20)

# funktsioon, mis määrab lille kasvufaasi
def lille_seisund(tehtud, kokku):
    if kokku == 0 or tehtud == 0:       #kui ülesandeid pole või ükski pole tehtud, on lille seeme
        return 'Seeme'
    
    protsent = tehtud / kokku * 100     # arvutame tehtud ülesannete protsendi
    
    if protsent < 50:    #kui tehtud on alla poole ülesannetest, on lill võrse
        return 'Võrse'
    
    elif protsent < 100:   #kui tehtud on vähemalt pool, kuid mitte kõik, on lill nupp
        return 'Nupp'
    
    else:    # kui kõik ülesanded on tehtud, hakkab lill õitsema
        return 'Õis'



def näita_aineid(): #funktsioon, mis kuvab õppeained programmi aknas
    
    # Eemaldame aknast varem kuvatud õppeainete nimed
    # Nii ei teki sama õppeainet ekraanile mitu korda
    for element in ainete_raam.winfo_children():
        element.destroy()


    for aine in ained: # käime läbi kõik sõnastikus olevad õppeained
        
        kokku = len(ained[aine]) # leiame, mitu ülesannet õppeainel kokku on
        tehtud = 0 # loendame tehtud ülesanded
        
        for ülesanne in ained[aine]:
            if ülesanne["tehtud"]:
                tehtud += 1
        
        #leiame lille kasvufaasi tehtud ülesannete põhjal
        seisund = lille_seisund(tehtud, kokku)
        
        kaart = tk.Frame( #loome iga õppeaine jaoks valge kaardi
            ainete_raam,
            bg="#FFFFFF",
            padx=20,
            pady=12,
            highlightbackground="#DFE9DB",
            highlightthickness=1
            )
        kaart.pack(fill="x", padx=10, pady=6) # paigutame kaardi õppeainete alasse
        
        
        # Loome iga õppeaine jaoks eraldi tekstielemendi
        aine_tekst = tk.Label(
            kaart,
            text=f"{aine}\n{tehtud}/{kokku} ülesannet\n{seisund}",
            font=('Nunito', 15),
            bg = '#FFFFFF',
            fg = '#47694F',
            justify="left"
            )
        
        aine_tekst.pack(anchor="w") # paigutame õppeaine nime aknasse
        
        kaart.bind( #seome kaardi hiireklõpsuga
            "<Button-1>",
            lambda sündmus, nimi=aine: ava_ülesanded(nimi)
            )
        
        aine_tekst.bind(
            "<Button-1>",
            lambda sündmus, nimi=aine: ava_ülesanded(nimi)
            )

pealkiri = tk.Label( #tk.Label = tekst aknasse
    aken, # siia kõik ilmub
    text = "Bloomie",
    font=("Sour Gummy", 40, "bold"), #kirjastiil, teksti suurus
    bg="#F4F8EF", # taustavärv
    fg="#47694F" # teksti värv (tume roheline)
    )
pealkiri.pack(pady=30) #jätab pealkirja kohale ja alla 30 pikslit vaba ruumi


# Loome tervitusteksti
tervitus = tk.Label(
    aken,
    text='Tere tulemast oma õppeaeda!',
    font=('Nunito', 16),
    bg='#F4F8EF',
    fg='#47694F'
    )

tervitus.pack(pady=10) # paigutame tervitusteksti pealkirja alla

# loome eraldi ala õppeainete kuvamiseks
# Frame on konteiner, mille sisse saame lisada teisi elemente
ainete_raam = tk.Frame(
    aken,
    bg='#F4F8EF'
    )


ainete_raam.pack(pady=10) #paigutame õppeainete ala tervitusteksti alla
näita_aineid() # kuvame programmi käivitamisel salvestatud õppeained

# Loome nupu uue õppeaine lisamiseks
aine_nupp = ttk.Button(
    aken,
    text='Lisa õppeaine',
    style='Bloomie.TButton',
    command=lisa_aine
    )
aine_nupp.pack(pady=10) # paigutame nupu aknasse

# funktsioon programmi sulgemiseks
def sulge_programm():
    print('Programmi sulgemine...', flush=True)
    aken.after(100, aken.destroy)

nupp =ttk.Button( #ttk.Button() loob programmi sulgemise nupu
    aken, # siia nuppu lisame
    text="Välju", #tekst nupul
    style='Välju.TButton',
    command=sulge_programm #nupule vajutamisel suletakse aken
    )
nupp.pack(pady=30) #jätab nupu kohale ja alla 30 pikslit vaba ruumi

aken.mainloop() # käivitame programmi graafilise kasutajaliidese, mainloop() hoiab akna avatuna ja ootab kasutaja tegevusi (nt nupu vajutamist või akna sulgemist)


