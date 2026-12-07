import tkinter as tk #impordime tkinteri, mis võimaldab luua graafilise kasutajaliidese, tk = edaspidi lühemaid käske
from pathlib import Path #impordime Pathi faili asukoha määramiseks
from tkinter import messagebox, simpledialog, ttk

from andmed import laadi_andmed, salvesta_andmed
from keritav_ala import loo_keritav_ala, hiireratta_kerimine


#meie programmi värvid
taust = "#F4F8EF"
valge = "#FFFFFF"
kaart = "#F6FAF4"
roheline = "#47694F"
# hele_roheline = "#B7D7B5"
hall = "#829A85"
piir = "#DFE9DB"

pildikaust = Path(__file__).parent / "lilled"


def loenda_tehtud(ülesanded):
    tehtud = 0
    for ülesanne in ülesanded:
        if ülesanne["tehtud"]:
            tehtud += 1
    return tehtud


def lille_seisund(tehtud, kokku):
    if kokku == 0 or tehtud == 0:       #kui ülesandeid pole või ükski pole tehtud, on lille seeme
        return "Seeme"
    
    protsent = tehtud / kokku * 100     # arvutame tehtud ülesannete protsendi
    
    if protsent < 50:    #kui tehtud on alla poole ülesannetest, on lill võrse
        return "Võrse"
    
    elif protsent < 100:   #kui tehtud on vähemalt pool, kuid mitte kõik, on lill nupp
        return "Nupp"
    
    else:    # kui kõik ülesanded on tehtud, hakkab lill õitsema
        return "Õis"

def saa_lillepilt(aine, seisund):
    värvid = ["roosa", "kollane", "lilla"]
    number = sum(ord(täht) for täht in aine) % 3
    värv = värvid[number]
    failinimed = {"Seeme": "seeme", "Võrse": "võrse", "Nupp": "nupp", "Õis": "õis"}
    failinimi = pildikaust / (failinimed[seisund] + "_" + värv + ".png")
    
    if not failinimi.exists():
        return None
    if str(failinimi) not in pildid:
        try:
            pildid[str(failinimi)] = tk.PhotoImage(file=str(failinimi))
        except tk.TclError:
            return None
    return pildid[str(failinimi)]


def puhasta(raam):  #eemaldame aknast varem kuvatud õppeainete nimed, nii ei teki sama õppeainet ekraanile mitu korda
    for element in raam.winfo_children():
        element.destroy()

def uuenda_kõik():
    näita_aineid()
    näita_ülesandeid()
    
    kokku = 0
    tehtud = 0
    
    for ülesanne in ained.values():
        kokku += len(ülesanded)
        tehtud += loenda_tehtud(ülesanded)
    kokkuvõte.config(text=f"{len(ained)} õppeainet • {tehtud} / {kokku} ülesannet")


def näita_aineid(): #funktsioon, mis kuvab õppeained programmi aknas
    
    koht = aia_canvas.yview()[0]
    puhasta(aia_sisu)
    aia_sisu.grid_columnconfigure(0, weight=1)
    aia_sisu.grid_columnconfigure(1, weight=1)
    
    if not ained:
        tk.Label(
            aia_sisu, tet="Sinu aed ootab esimest õppeainet!\nLisa üks õppeaine, et alustada.",
            font=(teksti_font, 13), fg=hall, bg=valge, justify="center"
            ).grid(row=0, column=0, columnspan=2, pady=95, padx=10)
    
    for indeks, aine in enumerate(ained):
        kokku = len(ained[aine])
        tehtud = loenda_tehtud(ained[aine])
        seisund = lille_seisund(tehtud, kokku)
        protsent = tehtud / kokku * 100 if kokku else 0
        valitud = (aine == valitud_aine)
        
        kaart = tk.Frame(
            aia_sisu, bg=kaart, padx=10, pady=12,
            highlightthickness=2 if valitud else 1,
            highlightbackground="#8FB997" if valitud else piir,
            cursor="hand2"
            )
        kaart.grid(row=indeks // 2, column=indeks % 2, sticky="nsew", padx=6, pady=7)
        kaart.grid_columnconfigure(0, weight=1)
        
        pilt = saalillepilt(aine, seisund)
        if pilt is None:
            lille_silt = tk.Label(kaart, text=seisund, bg=kaart, fg=roheline,
                                  font=(teksti_font, 15), height=6)
        else:
            lille_silt = tk.Label(kaart, image=pilt, bg=kaart)
        lille_silt.grid(row=0, column=0)
        
        nime_silt = tk.Label(
            kaart, text=aine, font=(teksti_font, 12, "bold"),
            bg=kaart, fg=roheline, wraplength=180, justify="center"
            )
        nime_silt.grid(row=1, column=0, pady=(0, 3))
        
        progressi_silt = tk.Label(
            kaart, text=f"{tehtud} / {kokku} ülesannet • {seisund}",
            font=(teksti_font, 10), bg=kaart, fg=hall
            )
        progressi_silt.grid(row=2, column=0, pady=(0, 7))
        
        riba = ttk.Progressbar(
            kaart, style="Aed.Horizontal.TProgressbar", maximum=100, value=protsent
            )
        riba.grid(row=3, column=0, padx=12, pady=(0, 2), sticky="ew")
        
        for element in (kaart, lille_silt, nime_silt, progressi_silt, riba):
            element.bind("<Button-1>", lambda e, nimi=aine: vali_aine(nimi))
    aken.after_idle(lambda: aia_canvas.yview_moveto(koht))

def vali_aine(aine):
    global valitud_aine
    valitud_aine = aine
    näita_aineid()
    näita_ülesandeid()


def näita_ülesandeid():
    koht = üles_canvas.yview()[0]
    puhasta(üles_sisu)
    puhasta(aine_teave)
    puhasta(nuppude_ala)
    
    if valitud_aine not in ained:
        tk.Label(
            üles_sisu, text="Vali vasakult õppeaine, \net näha selle ülesandeid.",
            bg=valge, fg=hall, font=(teksti_font, 13), justify="center"
            ).pack(pady=70)
        return
    
    tehtud = loenda_tehtud(ained[valitud_aine])
    kokku = len(ained[valitud_aine])
    protsent = tehtud / kokku * 100if kokku else 0
    
    tk.Label(
        aine_teave, text=velitud_aine, font=(teksti_font, 15, "bold"),
        bg=valge, fg=roheline, wraplength=260, justify="left"
        ).pack(anchor="w")
    tk.Label(
        aine_teave, text=f"{tehtud} / {kokku} ülesannet tehtud",
        font=(teksti_font, 10), bg=valge, fg=hall
        ).pack(anchor="w", pady=(3, 5))
    ttk.Progressbar(
        aine_teave, style="Aed.Horizontal.TProgressbar", maximum=100, value=protsent
        ).pack(fill="x", pady=(0, 7))
    
    if not ained[valitud_aine]:
        tk.Label(
            üles_sisu, text="Ülesandeid veel ei ole.\nLisa oma esimene ülesanne!",
            bg=valge, fg=hall, font=(teksti_font, 12), justify="center"
            ).pack(pady=50)
    
    for indeks, ülesanne in enumerate(ained[valitud_aine]):
        rida = tk.Frame(üles_sisu, bg=kaart, padx=9, pady=8)
        rida.pack(fill="x", padx=5, pady=5)
        
        märgitud = tk.BooleanVar(value=ülesanne["tehtud"])
        tk.Checkbutton(
            rida, text=ülesanne["nimi"], variable=märgitud,
            bg=kaart, activebackground=kaart,
            fg=hall if ülesanne ["tehtud"] else roheline,
            font=(teksti_font, 12), anchor="w", justify="left", wraplength=235,
            command=lambda i=indeks, m=märgitud: muuda_olekut(i, m.get())
            ).pack(side="left", fill="x", expand=True)
        
        ttk.Button(
            rida, text="✎", width=3, style="Väike.TButton",
            command=lambda i=indeks: muuda_ülesannet(i)
            ).pack(side="right", padx=(4, 0))
        ttk.Button(
            rida, text="x", width=3, style="Oht.TButton",
            command=lambda i=indeks: kustuta_ülesanne(i)
            ).pack(side="right", padx=(4, 0))
    
    ttk.Button(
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


def lisa_aine():
    global valitud_aine
    nimi = simpledialog.askstring("Lisa õppeaine", "Sisesta õppeaine nimi:", parent=aken)
    if nimi is None or nimi.strip() == "":
        return
    nimi = nimi.strip()
    
    for aine in ained:
        if aine.caswhold() == nimi.casehold():
            messagebox.showinfo("Bloomie", "See õppeaine on juba olemas!", parent=aken)
            return
    
    ained[nimi] = []
    valitud_aine = nimi
    salvesta_andmed(ained)
    uuenda_kõik()


def lisa_ülesanne():
    if valitud_aine not in ained:
        return
    nimi = simpledialog.askstring("Lisa ülesanne", "Sisesta ülesande nimi:", parent=aken)
    if nimi is None or nimi.strip == "":
        return
    
    ained[valitud_aine].append({"nimi": nimi.strip(), "tehtud": False})
    salvesta_andmed(ained)
    uuenda_kõik

def muuda_olekut(indeks, tehtud):
    ained[valitud_aine][indeks]["tehtud"] = bool(tehtud)
    salvesta_andmed(ained)
    uuenda_kõik()


def muuda_ülesannet(indeks):
    vana_nimi = ained[valitud_aine][indeks]["nimi"]
    nimi = simpledialog.askstring(
        "Muuda ülesannet", "Ülesande uus nimi:", initialvalue=vana_nimi, parent=aken
        )
    if nimi is None or nimi.strip() == "":
        return
    ained[valitud_aine][indeks]["nimi"] = nimi.strip()
    salvesta_andmed(ained)
    uuenda_kõik()


def kustuta_ülesanne(indeks):
    nimi = ained[valitud_aine][indeks]["nimi"]
    if messagebox.askyesno("Kustuta ülesanne", f"Kas kustutada ülesanne «{nimi}»?", parent=aken):
        del ained[valitud_aine][indeks]
        salvesta_andmed(ained)
        uuenda_kõik()


def muuda_aine_nime():
    global ained, valitud_aine
    vana_nimi = valitud_aine
    if vana_nimi not in ained:
        return
    uus_nimi = simpledialog.askstring(
        "Muuda õppeainet", "Õppeaine uus nimi:", initialvalue=vana_nimi, parent=aken
        )
    if uus_nimi is None or uus_nimi.strip() == "":
        return
    uus_nimi = uus_nimi.strip()
    
    for aine in ained:
        if aine != vana_nimi and aine.casefold() == uus_nimi.casefold():
            messagebox.showinfo("Bloomie", "See õppeaine on juba olemas!", paremt=aken)
            return
    
    uued_ained = {}
    for aine, ülesanded in ained.items():
        if aine == vana_nimi:
            uued_ained[uus_nimi] = ülesanded
        else:
            uued_ained[aine] = ülesanded
    
    ained = uued_ained
    valitud_aine = uus_nimi
    salvesta_andmed(ained)
    uuenda_kõik()


def kustuta_aine():
    global valitud_aine
    if valitud_aine not in ained:
        return
    nõus = messagebox.askyesno(
        "Kustuta õppeaine", f"Kas kustutada «{valitud_aine}» ja kõik selle ülesanded",
        parent=aken
    )
    if not nõus:
        return
    del ained[valitud_aine]
    valitud_aine = list(ained)[0] if ained else None
    salvesta_andmed(ained)
    uuenda_kõik()


def loo_stiilid():
    stiil = ttk.Style()
    stiil.theme_use("clam")
    stiil.configure(
        "Bloomie.TButton", font=(teksti_font, 12, "bold"),
        background="#B7D7B5", foreground="#30573A", padding=(14, 9), borderwidth=0
        )
    stiil.configure(
        "Väike.TButton", font=(teksti_font, 10),
        background="#E8F0E4", foreground=roheline, padding=(9, 6), borderwidth=0
        )
    stiil.configure(
        "Oht.TButton", font=(teksti_font, 10),
        background="#F8E9E8", foreground="#955D5D", padding=(9, 6), borderwidth=0
        )
    stiil.configure(
        "Aed.Horizontal.TProgressbar", troughcolor="#E6EFE1",
        background="#7EAF89", thickness=9, borderwidth=0
        )


def loo_aken():
    global kokkuvõte, aia_canvas, aia_sisu, üles_canvas, üles_sisu
    global aine_teave, nuppude_ala
    
    loo stiilid()
    
    päis = tk.Frame(aken, bg=taust)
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
    
    põhiala = tk.Frame(aken, bg=taust)
    põhiala.pack(fill="both", expand=True, padx=22, pady=(5, 16))
    põhiala.grid_columnconfigure(0, weight=3, unoform="paneel")
    põhiala.grid_columnconfigure(1, weight=2, uniform="paneel")
    põhiala.grid_rowconfigure(0, weight=1)
    
    aia_paneel = tk.Frame(põhiala, bg=valge, highlightthickness=1, highlightbackground=piir)
    aia_paneel.grid(row=0, column=0, sticky="nsew", padx=(0, 7))
    aia_paneel.grid_rowconfigure(1, weight=1)
    aia_paneel.grid_columnconfigure(0, weight=1)
    
    üles_paneel = tk.Frame(põhiala, bg=valge, highlightthickness=1, highlightbackground=piir)
    üles_paneel.grid(row=0, column=1, sticky="nsew", padx=(7, 0))
    üles_paneel.grid_rowconfigure(2, weight=1)
    üles_paneel.grid_columnconfigure(0, weight=1)
    
    aia_päis = tk.Frame(aia_paneel, bg=valge)
    aia_päis.grid(row=0, column=0, sticky="ew", padx=18, pady=(18, 12))
    tk.Label(
        aia_päis, text="Minu aed", font=(teksti_font, 18, "bold"),
        bg=valge, fg=roheline
        ).pack(side="left")
    ttk.Button(
        aia_päis, text"+ Lisa õppeaine", style="Bloomie.TButton", command=lisa_aine
        ).pack(side="right")
    aia_ala, aia_canvas, aia_sisu = loo_keritav_ala(aia_paneel)
    aia_ala.grid(row=1, column=0, sticky="nsew", padx=12, pady=(0, 14))
    
    üles_päis = tk.Frame(üles_paneel, bg=valge)
    üles_päis.grid(row=0, column=0, sticky="ew", padx=18, pady=(18, 10))
    tk.Label(
        üles_päis, text="Ülesanded", font=(teksti_font, 18, "bold"),
        bg=valge, fg=roheline
        ).pack(side="left")
    aine_teave = tk.Frame(üles_paneel, bg=valge)
    aine_teave.grid(row=1, column=0, sticky="ew", padx=18, pady=(4, 9))
    üles_ala, üles_canvas, üles_sisu = loo_keritav_ala(üles_paneel)
    üles_ala.grid(row=2, column=0, sticky="nsew", padx=13)
    nuppude_ala = tk.Frame(üles_paneel, bg=valge)
    nuppude_ala.grid(row=3, column=0, sticky="ew", padx=18, pady=(10, 18))
    
    aken.bind_all("MouseWheel>", lambda e: hiireratta_kerimine(e, aia_canvas, üles_canvas))
    aken.bind_all("<Button-4>", lambda e: hiireratta_kerimine(e, aia_canvas, üles_canvas))
    aken.bind_all("<Button-5>", lambda e: hiireratta_kerimine(e, aia_canvas, üles_canvas))
    uuenda_kõik()

    
    
    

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


