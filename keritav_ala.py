# See fail vastutab õppeainete ja ülesannete nimekirjade kerimise eest

import tkinter as tk #graafilise kasutajaliidese loomiseks
from tkinter import ttk #kerimisriba loomiseks

def loo_keritav_ala(vanem, taust='#FFFFFF'):   #loob ala, mida saab üles ja alla kerida  
    # loome raami
    väline = tk.Frame(vanem, bg=taust)
    
    # looma ala, kus näitame ülesandeid või õppeaineid
    canvas = tk.Canvas(väline, bg=taust, highlightthickness=0)
    
    
    riba = ttk.Scrollbar(     #lisame kerimisriba
        väline,
        orient='vertical',
        command=canvas.yview
        )
    
    # seome kerimisriba canvas-alaga
    canvas.configure(yscrollcommand=riba.set)
    
    #paigutame canvase vasakule ja lubale sellel vaba ruumi täita
    canvas.pack(side='left', fill='both', expand=True)
    
    #paigutame kerimisriba paremale
    riba.pack(side='right', fill='y')
    
    #loome raami, kuhu lisame õppeained või ülesanded
    sisu = tk.Frame(canvas, bg=taust)
    
    
    #lisame sisu canvase sisse vasakusse ülanurka
    aken = canvas.create_window((0,0), window=sisu, anchor='nw')
    
    # kui sisu suurus muutub, uuendame keritava ala piire
    sisu.bind(
        '<Configure>',
        lambda e: canvas.configure(scrollregion=canvas.bbox('all'))
        )
    
    
    # kui canvase laius muutub, muudame ka sisu laiust
    canvas.bind(
        '<Configure>',
        lambda e: canvas.itemconfigure(aken, width=e.width)
        )
    
    # tagastame loodud elemendid, et neid saaks kasutada peaaknas
    return väline, canvas, sisu



def hiireratta_kerimine(sündmus, aia_canvas, üles_canvas):   #võimaldab nimekirju hiirerattaga kerida
    #leiame elemendi, mille kohal hiir asub
    vidin = sündmus.widget
    # kontrollime elementi ja vajadusel selle ülemisi raame
    while vidin is not None:
        #kontrollime, kas hiir asub aia või ülesannete ala kohal
        if vidin == aia_canvas or vidin == üles_canvas:
            
            if sündmus.num == 4 or sündmus.delta > 0:    #kui kerime üles, kasutame negatiivset suunda
                suund = -1
                
                
            else:      # muidu kerime alla
                suund = 1
                
            # kerime nimekirja kaks ühikut valitud suunas
            vidin.yview_scroll(suund * 2, 'units')
            
            return    #lõpetame funktsiooni pärast kerimist
        
        
        
        vidin = vidin.master    # kui praegune element ei ole canvas, kontrollime selle ülemist elementi