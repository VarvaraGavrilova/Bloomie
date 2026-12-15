"""
Projekti nimi: Bloomie
Autorid: Elmira Rafiyeva, Varvara Gavrilova

Bloomie on õppeülesannete haldamise programm, kus iga õppeaine jaoks kasvab virtuaalne lill.
Ülesannete täitmisel lill kasvab ja lõpuks õitseb.

Programmi käivitamine:
1. Ava fail bloomie.py Thonnys
2. Käivita programm (F5)
3. Lisa õppeaineid ja ülesandeid ning märgi need tehtuks

Programmi töötamiseks on vaja faile:
andmed.py, keritav_ala.py ja kausta lilled
Andmed salvestatakse faili andmed.json

Abivahendid: ChatGPT (lillepiltide loomine, kasutajaliidese koodi kirjutamisel abistamine ja vigade leidmine).
"""

import tkinter as tk #kasutame tkinteri graafilise kasutajaliidese loomiseks
from pathlib import Path #aitab leida pildikausta asukoha
from tkinter import messagebox, simpledialog, ttk #messagebox näitab teateid, simpledialog küsib kasutajalt teksti ja ttk annab valmis kujundusega nupud

#kasutame kahes teises failis tehtud abifunktsioone
from andmed import laadi_andmed, salvesta_andmed
from keritav_ala import loo_keritav_ala, hiireratta_kerimine


#meie programmi värvid
taust = "#F4F8EF"
valge = "#FFFFFF"
kaart_värv = "#F6FAF4"
roheline = "#47694F"
hall = "#829A85"
piir = "#DFE9DB"

pildikaust = Path(__file__).parent / "lilled" #lillepildid asuvad kaustas "lilled", mis on bloomie.py kõrval


def loenda_tehtud(ülesanded):
    """Loendab tehtud ülesannete arvu"""
    tehtud = 0
    for ülesanne in ülesanded:
        if ülesanne["tehtud"]:
            tehtud += 1
    return tehtud


def lille_seisund(tehtud, kokku):
    """Määrab lille kasvufaasi tehtud ülesannete järgi."""
    if kokku == 0 or tehtud == 0:       #kui ülesandeid pole või ükski pole tehtud, on lille seeme
        return "Seeme"
    
    protsent = tehtud / kokku * 100     # arvutame tehtud ülesannete protsendi
    
    if protsent < 50:    #kui tehtud on alla poole ülesannetest, on lill võrse
        return "Võrse"
    
    elif protsent < 100:   #kui tehtud on vähemalt pool, kuid mitte kõik, on lill nupp
        return "Nupp"
    
    else:    # kui kõik ülesanded on tehtud, hakkab lill õitsema (on lill õis)
        return "Õis"

def saa_lillepilt(aine, seisund): #leiame õppeainele sobiva lillepildi
    värvid = ["roosa", "kollane", "lilla"]
    number = sum(ord(täht) for täht in aine) % 3 #valime aine nime põhjal ühe kolmest värvist, et sama aine lill ei muutuks juhuslikult
    värv = värvid[number]
    #iga kasvufaili jaoks on eraldi pildifail
    failinimed = {"Seeme": "seeme", "Võrse": "võrse", "Nupp": "nupp", "Õis": "õis"}
    failinimi = pildikaust / (failinimed[seisund] + "_" + värv + ".png")
    
    if not failinimi.exists(): #kui pilti ei leitud, näitame hiljem selle asemel kasvufaasi nime
        return None
    if str(failinimi) not in pildid: #laeme pildi ainult ühe korra ja hoiame seda sõnastikus "pildid"
        try:
            pildid[str(failinimi)] = tk.PhotoImage(file=str(failinimi))
        except tk.TclError:
            return None
    return pildid[str(failinimi)]


def puhasta(raam):  #eemaldame aknast varem kuvatud õppeainete nimed, nii ei teki sama õppeainet ekraanile mitu korda
    for element in raam.winfo_children():
        element.destroy()

def uuenda_kõik(): #kui ülesannetes midagi muutub, uuendame aia, ülesanded ja kokkuvõte
    näita_aineid()
    näita_ülesandeid()
    
    kokku = 0 #arvutame kõikide õppeainete ülesanded kokku
    tehtud = 0
    
    for ülesanded in ained.values():
        kokku += len(ülesanded)
        tehtud += loenda_tehtud(ülesanded)
    kokkuvõte.config(text=f"{len(ained)} õppeainet • {tehtud} / {kokku} ülesannet")


def näita_aineid(): #funktsioon, mis kuvab vasakul pool õppeainete kaardid koos lilledega
    
    #jätame meelde kerimisriba asukoha, et see pärast uuendamist ei hüppaks algusesse
    koht = aia_canvas.yview()[0]
    puhasta(aia_sisu)
    aia_sisu.grid_columnconfigure(0, weight=1)
    aia_sisu.grid_columnconfigure(1, weight=1)
    
    if not ained: #kui õppeaineid veel ei ole, näitame alustamiseks väikest teadet
        tk.Label(
            aia_sisu, text="Sinu aed ootab esimest õppeainet!\nLisa üks õppeaine, et alustada.",
            font=(teksti_font, 16), fg=hall, bg=valge, justify="center"
            ).grid(row=0, column=0, columnspan=2, pady=155, padx=10)
    
    #iga õppeaine saab oma kaardi, kaardid paiknevad kahes veerus
    for indeks, aine in enumerate(ained):
        kokku = len(ained[aine])
        tehtud = loenda_tehtud(ained[aine])
        seisund = lille_seisund(tehtud, kokku)
        protsent = tehtud / kokku * 100 if kokku else 0 #kui ülesandeid pole, on protsent 0 (väldime nulliga jagamist)
        valitud = (aine == valitud_aine)
        
        kaart = tk.Frame( #valitud õppeaine kaardil on veidi tugevam raam
            aia_sisu, bg=kaart_värv, padx=10, pady=12,
            highlightthickness=2 if valitud else 1,
            highlightbackground="#8FB997" if valitud else piir,
            cursor="hand2"
            )
        #// annab rea numbri ja % veeru numbri (0 või 1)
        kaart.grid(row=indeks // 2, column=indeks % 2, sticky="nsew", padx=6, pady=7)
        kaart.grid_columnconfigure(0, weight=1)
        
        pilt = saa_lillepilt(aine, seisund) #näitame pilti; kui pilti ei leita, näitame kasvufaasi teksti
        if pilt is None:
            lille_silt = tk.Label(kaart, text=seisund, bg=kaart_värv, fg=roheline,
                                  font=(teksti_font, 15), height=6)
        else:
            lille_silt = tk.Label(kaart, image=pilt, bg=kaart_värv)
        lille_silt.grid(row=0, column=0)
        
        nime_silt = tk.Label(
            kaart, text=aine, font=(teksti_font, 12, "bold"),
            bg=kaart_värv, fg=roheline, wraplength=180, justify="center"
            )
        nime_silt.grid(row=1, column=0, pady=(0, 3))
        
        progressi_silt = tk.Label( #näitame kaardil tehtud ülesannete arvu ja lille kasvufaasi
            kaart, text=f"{tehtud} / {kokku} ülesannet • {seisund}",
            font=(teksti_font, 10), bg=kaart_värv, fg=hall
            )
        progressi_silt.grid(row=2, column=0, pady=(0, 7))
        
        riba = ttk.Progressbar( #progressiriba pikkus näitab valminud ülesannete protsenti
            kaart, style="Aed.Horizontal.TProgressbar", maximum=100, value=protsent
            )
        riba.grid(row=3, column=0, padx=12, pady=(0, 2), sticky="ew")
        
        #kaardile või selle osadele vajutades valime vastava õppeaine
        for element in (kaart, lille_silt, nime_silt, progressi_silt, riba):
            element.bind("<Button-1>", lambda e, nimi=aine: vali_aine(nimi))
    #taastame pärast kaartide uuendamist eelmise kerimiskoha
    aken.after_idle(lambda: aia_canvas.yview_moveto(koht))

def vali_aine(aine): #salvestame valitud õppeaine nime ja uuendame ekraani
    global valitud_aine #global tähendab, et muudame väljaspool funktsiooni olevat muutujat
    valitud_aine = aine
    näita_aineid()
    näita_ülesandeid()


def näita_ülesandeid(): #kuvame paremal valitud õppeaine ülesanded
    koht = üles_canvas.yview()[0] #säilitame ülesannete nimekirja kerimiskoha
    puhasta(üles_sisu)
    puhasta(aine_teave)
    puhasta(nuppude_ala)
    
    if valitud_aine not in ained: #kui ühtegi õppeainet ei ole valitud, ei saa ülesandeid näidata
        tk.Label(
            üles_sisu, text="Vali vasakult õppeaine, \net näha selle ülesandeid.",
            bg=valge, fg=hall, font=(teksti_font, 16), justify="center"
            ).pack(pady=150)
        return
    
    tehtud = loenda_tehtud(ained[valitud_aine]) #arvutame valitud õppeaine edenemise
    kokku = len(ained[valitud_aine])
    protsent = tehtud / kokku * 100 if kokku else 0
    
    tk.Label(
        aine_teave, text=valitud_aine, font=(teksti_font, 15, "bold"),
        bg=valge, fg=roheline, wraplength=260, justify="left"
        ).pack(anchor="w")
    tk.Label(
        aine_teave, text=f"{tehtud} / {kokku} ülesannet tehtud",
        font=(teksti_font, 10), bg=valge, fg=hall
        ).pack(anchor="w", pady=(3, 5))
    ttk.Progressbar(
        aine_teave, style="Aed.Horizontal.TProgressbar", maximum=100, value=protsent
        ).pack(fill="x", pady=(0, 7))
    
    if not ained[valitud_aine]: #kui aine on tühi, anname kasutajale teada
        tk.Label(
            üles_sisu, text="Ülesandeid veel ei ole.\nLisa oma esimene ülesanne!",
            bg=valge, fg=hall, font=(teksti_font, 12), justify="center"
            ).pack(pady=50)
    
    for indeks, ülesanne in enumerate(ained[valitud_aine]): #loome iga ülesande jaoks eraldi rea ja märkeruudu
        rida = tk.Frame(üles_sisu, bg=kaart_värv, padx=9, pady=8)
        rida.pack(fill="x", padx=5, pady=5)
        
        märgitud = tk.BooleanVar(value=ülesanne["tehtud"]) #BooleanVar hoiab märkeruudu väärtust: True või False
        tk.Checkbutton(
            rida, text=ülesanne["nimi"], variable=märgitud,
            bg=kaart_värv, activebackground=kaart_värv,
            fg=hall if ülesanne ["tehtud"] else roheline,
            font=(teksti_font, 12), anchor="w", justify="left", wraplength=235,
            command=lambda i=indeks, m=märgitud: muuda_olekut(i, m.get()) #lambda abil anname funktsioonile just selle ülesande indeksi ja märkeruudu väärtuse
            ).pack(side="left", fill="x", expand=True)
        
        ttk.Button( #pliiatsinupuga saab muuta ülesande nime
            rida, text="✎", width=3, style="Väike.TButton",
            command=lambda i=indeks: muuda_ülesannet(i)
            ).pack(side="right", padx=(4, 0))
        ttk.Button( #ristinupuga saab ülesande kustutada
            rida, text="x", width=3, style="Oht.TButton",
            command=lambda i=indeks: kustuta_ülesanne(i)
            ).pack(side="right", padx=(4, 0))
    
    ttk.Button( #alumised nupud võimaldavad lisada ülesandeid ja hallata õppeainet
        nuppude_ala, text="+ Lisa ülesanne", style="Bloomie.TButton",
        command=lisa_ülesanne
        ).pack(fill="x", pady=(0, 9))
    tk.Frame(nuppude_ala, height=1, bg=piir).pack(fill="x", pady=(0, 9))
    ttk.Button(
        nuppude_ala, text="Muuda aine nime", style="Väike.TButton",
        command=muuda_aine_nime
        ).pack(side="left")
    ttk.Button(
        nuppude_ala, text="Kustuta aine", style="Oht.TButton",
        command=kustuta_aine
        ).pack(side="right")
    aken.after_idle(lambda: üles_canvas.yview_moveto(koht))


def lisa_aine(): #küsime uue õppeaine nime ja lisame selle sõnastikku
    global valitud_aine
    #askstring avab väikese sisestusakna
    nimi = simpledialog.askstring("Lisa õppeaine", "Sisesta õppeaine nimi:", parent=aken)
    #kui kasutaja ei kirjuta midagi või vajutab Cancel, lõpetame
    if nimi is None or nimi.strip() == "":
        return
    nimi = nimi.strip()
    
    for aine in ained: #kontrollime, et sama õppeainet ei lisataks mitu korda (nt MMP ja mmp)
        if aine.casefold() == nimi.casefold():
            messagebox.showinfo("Bloomie", "See õppeaine on juba olemas!", parent=aken)
            return
    
    ained[nimi] = [] #uuel õppeainel ei ole alguses ühtegi ülesannet
    valitud_aine = nimi
    salvesta_andmed(ained)
    uuenda_kõik()


def lisa_ülesanne(): #lisame valitud õppeaine juurde uue ülesande
    if valitud_aine not in ained:
        return
    nimi = simpledialog.askstring("Lisa ülesanne", "Sisesta ülesande nimi:", parent=aken)
    if nimi is None or nimi.strip() == "":
        return
    
    #iga ülesanne on sõnastik nime ja tehtud-väärtusega
    ained[valitud_aine].append({"nimi": nimi.strip(), "tehtud": False})
    salvesta_andmed(ained)
    uuenda_kõik()

def muuda_olekut(indeks, tehtud): #kui kasutaja vajutab märkeruutu, muudame ülesande tehtud-olekut
    ained[valitud_aine][indeks]["tehtud"] = bool(tehtud)
    salvesta_andmed(ained)
    uuenda_kõik()


def muuda_ülesannet(indeks): #võimaldame muuta juba olemasoleva ülesande nime
    vana_nimi = ained[valitud_aine][indeks]["nimi"] #näitame sisestusaknas alguses vana nime
    nimi = simpledialog.askstring(
        "Muuda ülesannet", "Ülesande uus nimi:", initialvalue=vana_nimi, parent=aken
        )
    if nimi is None or nimi.strip() == "":
        return
    ained[valitud_aine][indeks]["nimi"] = nimi.strip()
    salvesta_andmed(ained)
    uuenda_kõik()


def kustuta_ülesanne(indeks): #kustutame ülesande ainult siis, kui kasutaja kinnitab oma valikut
    nimi = ained[valitud_aine][indeks]["nimi"]
    if messagebox.askyesno("Kustuta ülesanne", f"Kas kustutada ülesanne «{nimi}»?", parent=aken):
        del ained[valitud_aine][indeks]
        salvesta_andmed(ained)
        uuenda_kõik()


def muuda_aine_nime(): #muudame õppeaine nime nii, et tema ülesanded alles jääksid
    global ained, valitud_aine #siin tuleb muuta ka üldist sõnastikku "ained"
    vana_nimi = valitud_aine
    if vana_nimi not in ained:
        return
    uus_nimi = simpledialog.askstring(
        "Muuda õppeainet", "Õppeaine uus nimi:", initialvalue=vana_nimi, parent=aken
        )
    if uus_nimi is None or uus_nimi.strip() == "":
        return
    uus_nimi = uus_nimi.strip()
    
    for aine in ained: #ka uus nimi ei tohi mõne teise õppeaine nimega kattuda
        if aine != vana_nimi and aine.casefold() == uus_nimi.casefold():
            messagebox.showinfo("Bloomie", "See õppeaine on juba olemas!", parent=aken)
            return
    
    uued_ained = {} #teeme uue sõnastiku, et õppeained jääksid samasse järjekorda
    for aine, ülesanded in ained.items():
        if aine == vana_nimi:
            uued_ained[uus_nimi] = ülesanded
        else:
            uued_ained[aine] = ülesanded
    
    ained = uued_ained
    valitud_aine = uus_nimi
    salvesta_andmed(ained)
    uuenda_kõik()


def kustuta_aine(): #kustutame õppeaine koos tema ülesannetega, kui kasutaja seda kinnitab
    global valitud_aine
    if valitud_aine not in ained:
        return
    nõus = messagebox.askyesno(
        "Kustuta õppeaine", f"Kas kustutada «{valitud_aine}» ja kõik selle ülesanded?",
        parent=aken
    )
    if not nõus:
        return
    del ained[valitud_aine]
    #valime järgmise allesjäänud aine või None, kui aed on tühi
    valitud_aine = list(ained)[0] if ained else None
    salvesta_andmed(ained)
    uuenda_kõik()


def loo_stiilid(): #määrame nuppude ja progressiribade värvid ning fondid
    stiil = ttk.Style()
    stiil.theme_use("clam")
    stiil.configure( #peamine roheline nupp uute ainete ja ülesannete lisamiseks
        "Bloomie.TButton", font=(teksti_font, 12, "bold"),
        background="#B7D7B5", foreground="#30573A", padding=(14, 9), borderwidth=0
        )
    stiil.configure( #väiksem nupp nimede muutmiseks
        "Väike.TButton", font=(teksti_font, 10),
        background="#E8F0E4", foreground=roheline, padding=(9, 6), borderwidth=0
        )
    stiil.configure( #helepunane nupp kustutamise jaoks
        "Oht.TButton", font=(teksti_font, 10),
        background="#F8E9E8", foreground="#955D5D", padding=(9, 6), borderwidth=0
        )
    stiil.configure( #roheline progressiriba
        "Aed.Horizontal.TProgressbar", troughcolor="#E6EFE1",
        background="#7EAF89", thickness=9, borderwidth=0
        )


def loo_aken(): #loome programmi peaakna sisu: vasakul aed, paremal ülesanded
    global kokkuvõte, aia_canvas, aia_sisu, üles_canvas, üles_sisu
    global aine_teave, nuppude_ala
    
    loo_stiilid() #kõigepealt määrame ühise kujunduse
    
    # Loome väljumisnupu akna alumisse paremasse nurka
    välju_nupp = ttk.Button(
        aken,
        text="Välju",
        style="Väike.TButton",
        command=aken.destroy
    )

    # Paigutame nupu alla paremale
    välju_nupp.pack(side="bottom", anchor="e", padx=24, pady=(0, 10))

    
    päis = tk.Frame(aken, bg=taust) #ülemises osas on programmi nimi ja kokkuvõte
    päis.pack(fill="x", padx=26, pady=(19, 9))
    tk.Label(
        päis, text="Bloomie", font=(pealkirja_font, 40, "bold"),
        bg=taust, fg=roheline
    ).pack(side="left")
    tk.Label(
        päis, text="Sinu väike õppeaed", font=(teksti_font, 12),
        bg=taust, fg=hall
        ).pack(side="left", padx=18, pady=(14, 0))
    kokkuvõte = tk.Label(päis, font=(teksti_font, 11), bg=taust, fg=hall)
    kokkuvõte.pack(side="right", pady=(16, 0))
    
    põhiala = tk.Frame(aken, bg=taust) #jagame põhiala kaheks osaks
    põhiala.pack(fill="both", expand=True, padx=22, pady=(5, 16))
    põhiala.grid_columnconfigure(0, weight=3, uniform="paneel") #grid aitab need kõrvuti paigutada
    põhiala.grid_columnconfigure(1, weight=2, uniform="paneel")
    põhiala.grid_rowconfigure(0, weight=1)
    
    #vasak paneel on õppeainete ja lillede jaoks
    aia_paneel = tk.Frame(põhiala, bg=valge, highlightthickness=1, highlightbackground=piir)
    aia_paneel.grid(row=0, column=0, sticky="nsew", padx=(0, 7))
    aia_paneel.grid_rowconfigure(1, weight=1)
    aia_paneel.grid_columnconfigure(0, weight=1)
    
    #parem paneel on valitud õppeaine ülesannete jaoks
    üles_paneel = tk.Frame(põhiala, bg=valge, highlightthickness=1, highlightbackground=piir)
    üles_paneel.grid(row=0, column=1, sticky="nsew", padx=(7, 0))
    üles_paneel.grid_rowconfigure(2, weight=1)
    üles_paneel.grid_columnconfigure(0, weight=1)
    
    #aia päises on pealkiri ja uue õppeaine lisamise nupp
    aia_päis = tk.Frame(aia_paneel, bg=valge)
    aia_päis.grid(row=0, column=0, sticky="ew", padx=18, pady=(18, 12))
    tk.Label(
        aia_päis, text="Minu aed", font=(teksti_font, 18, "bold"),
        bg=valge, fg=roheline
        ).pack(side="left")
    ttk.Button(
        aia_päis, text="+ Lisa õppeaine", style="Bloomie.TButton", command=lisa_aine
        ).pack(side="right")
    aia_ala, aia_canvas, aia_sisu = loo_keritav_ala(aia_paneel) #lisame aia alla keritava ala
    aia_ala.grid(row=1, column=0, sticky="nsew", padx=12, pady=(0, 14))
    
    #loome parema paneeli pealkirja
    üles_päis = tk.Frame(üles_paneel, bg=valge)
    üles_päis.grid(row=0, column=0, sticky="ew", padx=18, pady=(18, 10))
    tk.Label(
        üles_päis, text="Ülesanded", font=(teksti_font, 18, "bold"),
        bg=valge, fg=roheline
        ).pack(side="left")
    #siia tulevad valitud õppeaine nimi ja edenemine
    aine_teave = tk.Frame(üles_paneel, bg=valge)
    aine_teave.grid(row=1, column=0, sticky="ew", padx=18, pady=(4, 9))
    #ka ülesannete nimekiri on keritav
    üles_ala, üles_canvas, üles_sisu = loo_keritav_ala(üles_paneel)
    üles_ala.grid(row=2, column=0, sticky="nsew", padx=13)
    #ülesannete alla tulevad lisamise, muutmise ja kustutamise nupud
    nuppude_ala = tk.Frame(üles_paneel, bg=valge)
    nuppude_ala.grid(row=3, column=0, sticky="ew", padx=18, pady=(10, 18))
    
    #seome hiireratta mõlema keritava alaga (eri süsteemidel on eri sündmused)
    aken.bind_all("<MouseWheel>", lambda e: hiireratta_kerimine(e, aia_canvas, üles_canvas))
    aken.bind_all("<Button-4>", lambda e: hiireratta_kerimine(e, aia_canvas, üles_canvas))
    aken.bind_all("<Button-5>", lambda e: hiireratta_kerimine(e, aia_canvas, üles_canvas))
    uuenda_kõik()

#kasutame samu fonte kogu programmis
pealkirja_font = "Sour Gummy"
teksti_font = "Nunito"


def käivita(): #loome akna, loeme salvestatud andmed ja käivitame Bloomie
    global aken, pildid, ained, valitud_aine
    
    aken = tk.Tk() #Tk() loob programmi peaakna
    aken.title("Bloomie")
    aken.geometry("1020x690")
    aken.minsize(780, 560)
    aken.configure(bg=taust)
    
    pildid = {} #Hoiame pildid mälus, et Tkinter neid ekraanilt ära ei kaotaks (Tkinter vajab piltide hoidmiseks sõnastikku)
    ained = laadi_andmed() #laeme õppeained ja ülesanded failist andmed.json
    valitud_aine = list(ained)[0] if ained else None #alguses valime esimese aine; kui aineid ei ole, siis pole midagi valitud
    
    loo_aken()
    aken.mainloop() # käivitame programmi graafilise kasutajaliidese, mainloop() hoiab akna avatuna ja ootab kasutaja tegevusi (nt nupu vajutamist või akna sulgemist)

#käivitame programmi ainult siis, kui avatakse see fail
if __name__ == "__main__":
    käivita()