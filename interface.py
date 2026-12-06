import tkinter as tk ##impordime tkinteri, mis võimaldab luua graafilise kasutajaliidese, tk = edaspidi lühemaid käske

aken = tk.Tk() #loome programmi peaakna, tk.Tk() loob uue akna ja salvestame selle muutujasse
aken.title("Bloomie") #pealkiri
aken.geometry("600x450") #akna suurus
aken.configure(bg="#F4F8EF") #tausta värv (hele roheline)

pealkiri = tk.Label( #tk.Label = tekst aknasse
    aken, # siia kõik ilmub
    text = "Bloomie",
    font=("Sour Gummy", 40, "bold"), #kirjastiil, teksti suurus
    bg="#F4F8EF", # taustavärv
    fg="#47694F" # teksti värv (tume roheline)
    )
pealkiri.pack(pady=30) #jätab pealkirja kohale ja alla 30 pikslit vaba ruumi

nupp =tk.Button( #tk.Button = teeme nuppu sulgemise jaoks
    aken, # siia nuppu lisame
    text="Välju", #tekst nupul
    font=("Nunito Sans", 12),
    command=aken.destroy #nupule vajutamisel suletakse aken
    )
nupp.pack(pady=30) #jätab nuppu kohale ja alla 30 pikslit vaba ruumi

aken.mainloop() # käivitame programmi graafilise kasutajaliidese, mainloop() hoiab akna avatuna ja ootab kasutaja tegevusi (nt nupu vajutamist või akna sulgemist)