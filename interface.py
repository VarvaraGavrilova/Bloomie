import tkinter as tk #impordime tkinteri, mis võimaldab luua graafilise kasutajaliidese, tk = edaspidi lühemaid käske

from tkinter import simpledialog # impordime simpledialogi, et küsida kasutajalt teksti eraldi aknas
from tkinter import ttk

aken = tk.Tk() #loome programmi peaakna, tk.Tk() loob uue akna ja salvestame selle muutujasse
aken.title("Bloomie") #pealkiri
aken.geometry("600x450") #akna suurus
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

ained = {} # loome tühja sõnastiku õppeainete ja ülesannete hoidmiseks

def lisa_aine():
    # avame väikese akna, kus kasutaja saab sisestada õppeaine nime.
    # askstring () tagastab sisestatud teksti
    # kui kasutaja vajutab Cancel, tagastatakse None
    nimi = simpledialog.askstring(
        'Lisa õppeaine',
        'Sisesta õppeaine nimi: ',
        parent=aken
        )
    
    if nimi is not None: # kontrollime, kas kasutaja ei vajutanud Cancel
        nimi = nimi.strip()
        
        if nimi != '': # kontrollime, et kasutaja ei sisestanud tühja nime
            if nimi not in ained:
                ained[nimi] = [] # lisame uue õppeaine sõnastikku
            
                näita_aineid()
                print('Lisatud õppeaine:', nimi)

            else:
                print('See õppeaine on juba olemas.')
            

def näita_aineid(): #funktsioon, mis kuvab õppeained programmi aknas
    
    # Eemaldame aknast varem kuvatud õppeainete nimed
    # Nii ei teki sama õppeainet ekraanile mitu korda
    for element in ainete_raam.winfo_children():
        element.destroy()


    for aine in ained: # käime läbi kõik sõnastikus olevad õppeained
        # Loome iga õppeaine jaoks eraldi tekstielemendi
        aine_tekst = tk.Label(
            ainete_raam,
            text=aine,
            font=('Nunito', 15),
            bg = '#F4F8EF',
            fg = '#47694F'
            )
        
        aine_tekst.pack(pady=5) # paigutame õppeaine nime aknasse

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

# Loome nupu uue õppeaine lisamiseks
aine_nupp = ttk.Button(
    aken,
    text='Lisa õppeaine',
    style='Bloomie.TButton',
    command=lisa_aine
    )
aine_nupp.pack(pady=10) # paigutame nupu aknasse

nupp =ttk.Button( #ttk.Button() loob programmi sulgemise nupu
    aken, # siia nuppu lisame
    text="Välju", #tekst nupul
    style='Välju.TButton',
    command=aken.destroy #nupule vajutamisel suletakse aken
    )
nupp.pack(pady=30) #jätab nupu kohale ja alla 30 pikslit vaba ruumi

aken.mainloop() # käivitame programmi graafilise kasutajaliidese, mainloop() hoiab akna avatuna ja ootab kasutaja tegevusi (nt nupu vajutamist või akna sulgemist)



            
    