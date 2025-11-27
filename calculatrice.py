
from tkinter import *

def afficher_menu():
    Menu_win = Toplevel(window)
    Menu_win.title('menu')

    def conv_dollard():
        valeur_dollard = 558.66
        try : 
            valeur = float(Entree.get())
            valeur = valeur / valeur_dollard
            Entree.delete( 0 , END)
            Entree.insert( 0 , valeur)
        except :
            Entree.delete( 0 , END)
            Entree.insert( 0 , ' Erreur')
    
    bouton_dollard = Button(Menu_win , text = 'Conversion en dollard' , font = ('Arial', 16 , 'bold'), bg ='#bdc3c7', fg = '#2c3e50', command = conv_dollard)
    bouton_dollard.grid(row=0, column=0, padx=10, pady=5)

    def conv_euro():
        valeur_euro = 655.96
        try :
            valeur = float(Entree.get())
            valeur = valeur / valeur_euro
            Entree.delete(0 , END)
            Entree.insert( 0 , valeur)
        except : 
            Entree.delete(0 , END )
            Entree.insert( 0 , 'Erreur')
    
    bouton_euro = Button(Menu_win , text = 'Conversion en euro' , font = ('Arial', 16 , 'bold'),bg ='#bdc3c7', fg = '#2c3e50' , command=conv_euro)
    bouton_euro.grid(row=1, column=0, padx=10, pady=5)

def inverse():
    try : 
        inv = float(Entree.get())
        Entree.delete ( 0 , END)
        Entree.insert( 0 , str(-inv))
    except : 
        Entree.delete(0 , END )
        Entree.insert( 0 , ' Erreur')

    

def affichage(valeur):
    Entree.insert(END , valeur)

def calculer():
    try : 
        resultat  = eval(Entree.get())
        Entree.delete(0, END)
        Entree.insert(0, resultat)
    except:
        Entree.delete(0 , END)
        Entree.insert(0, 'ERREUR')

def effacer():
    Entree.delete(0 , END)


# creation de la fenetre 

window = Tk()

# personnalisation de la fenetre 

window.title('Ma calculatrice')
window.iconbitmap('calculatrice.ico')
window.geometry("720x480")
window.config(bg = '#ecf0f1')

# Configuration des colonnes (4 colonnes)
for i in range(4):
    window.columnconfigure(i, weight=1, minsize=80)

# Configuration des lignes (6 lignes)
for i in range(6):
    window.rowconfigure(i, weight=1, minsize=80)

# Creation du label entry 

Entree = Entry(window , font = ('helvetica' , 18 , 'bold'))
Entree.grid( row = 0 , column = 0 , columnspan=4 , sticky='nsew')
#Entree.insert(0 , 'Entrez vos operations')

# Creation de l'image 

image = PhotoImage(file="cal_noir.png").subsample(10 , 10)

# Creation des boutons de le calculatrice 

bouton0 = Button(window , text ="0" ,font=('Arial', 16, 'bold') , bg ='#bdc3c7', fg = '#2c3e50' , command =lambda:affichage('0'))
bouton1 = Button(window , text ="1" ,font=('Arial', 16, 'bold') , bg ='#bdc3c7', fg = '#2c3e50', command =lambda:affichage('1'))
bouton2 = Button(window , text ="2",font=('Arial', 16, 'bold') , bg ='#bdc3c7', fg = '#2c3e50', command =lambda:affichage('2'))
bouton3 = Button(window , text ="3",font=('Arial', 16, 'bold') , bg ='#bdc3c7', fg = '#2c3e50', command =lambda:affichage('3'))
bouton4 = Button(window , text ="4",font=('Arial', 16, 'bold') , bg ='#bdc3c7', fg = '#2c3e50', command =lambda:affichage('4'))
bouton5 = Button(window , text ="5",font=('Arial', 16, 'bold') , bg ='#bdc3c7', fg = '#2c3e50', command =lambda:affichage('5'))
bouton6 = Button(window , text ="6",font=('Arial', 16, 'bold') , bg ='#bdc3c7', fg = '#2c3e50', command =lambda:affichage('6'))
bouton7 = Button(window , text ="7",font=('Arial', 16, 'bold') , bg ='#bdc3c7', fg = '#2c3e50', command =lambda:affichage('7'))
bouton8 = Button(window , text ="8",font=('Arial', 16, 'bold') , bg ='#bdc3c7', fg = '#2c3e50', command =lambda:affichage('8'))
bouton9 = Button(window , text ="9",font=('Arial', 16, 'bold') , bg ='#bdc3c7', fg = '#2c3e50', command =lambda:affichage('9'))
bouton_plus = Button(window , text ="+" ,font=('Arial', 16, 'bold') ,  bg='#3498db', command =lambda:affichage('+'))
bouton_moins = Button(window , text ="-",font=('Arial', 16, 'bold') ,  bg='#3498db', command =lambda:affichage('-'))
bouton_fois = Button(window , text ="*",font=('Arial', 16, 'bold') ,  bg='#3498db', command =lambda:affichage('*'))
bouton_division = Button(window , text ="/",font=('Arial', 16, 'bold') ,  bg='#3498db', command =lambda:affichage('/'))
bouton_egal = Button(window , text ="=",font=('Arial', 16, 'bold') ,  bg='#3498db', command = calculer)
bouton_effacer = Button(window , text ="AC",font=('Arial', 16, 'bold') ,  bg='#3498db', command =effacer)
bouton_virgule = Button(window , text = "." , font=('Arial', 16 , 'bold') ,  bg='#3498db', command =lambda:affichage('.'))
bouton_mod = Button(window , text = "%" , font=('Arial', 16 , 'bold') ,  bg='#3498db', command =lambda:affichage('%'))
bouton_inverse = Button (window , text = "Inv" , font=('Arial', 16 , 'bold') ,  bg='#3498db' , command = inverse)

bouton = Button(window , image = image , text = 'menu' , command= afficher_menu , compound = 'top')

bouton_effacer.grid(row = 1, column = 0, sticky='nsew')
bouton_division.grid(row = 1 , column = 3, sticky='nsew')
bouton_fois.grid(row = 2 , column = 3, sticky='nsew')
bouton_moins.grid(row = 3 , column = 3, sticky='nsew')
bouton_plus.grid(row = 4 , column = 3, sticky='nsew' )
bouton_egal.grid(row = 5 , column = 3,sticky='nsew')
bouton_virgule.grid(row = 5 , column = 2, sticky='nsew')
bouton_mod.grid(row = 1 , column = 2 ,sticky='nsew')
bouton_inverse.grid(row = 1 , column = 1, sticky='nsew')
bouton0.grid(row = 5 , column = 1 , sticky='nsew')
bouton1.grid(row = 4 , column = 0 , sticky='nsew')
bouton2.grid(row = 4 , column = 1, sticky='nsew')
bouton3.grid(row = 4 , column = 2, sticky='nsew')
bouton4.grid(row = 3 , column = 0, sticky='nsew')
bouton5.grid(row = 3 , column = 1, sticky='nsew')
bouton6.grid(row = 3 , column = 2, sticky='nsew' )
bouton7.grid(row = 2 , column = 0, sticky='nsew')
bouton8.grid(row = 2 , column = 1, sticky='nsew')
bouton9.grid(row = 2 , column = 2, sticky='nsew')

bouton.grid(row= 5 , column = 0 , sticky='nsew')

# Afficher la fenetre 

window.mainloop()