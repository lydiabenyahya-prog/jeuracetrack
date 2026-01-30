from fltk import *
from math import *
from random import *
from time import sleep
#taille_fenetre = 

def case_vers_pixel(case,plateau):
	"""
	Reçoit les coordonnées d'une case du plateau sous la forme d'un couple
	d'entiers (colonne, ligne) et renvoie les coordonnées du centre de cette
	case sous la forme d'un couple de flottants (abscisse, ordonnée). 

	Ce calcul prend en compte la taille de chaque case, donnée par la variable
	globale `taille_case`.

	>>> taille_case = 13*47/13
	>>> case_vers_pixel((4, 6))
	(211.5, 305.5)
	"""

	nb_colonnes=len(plateau[0])
	nb_lignes= len(plateau)

	taille_cellule=55-(nb_colonnes+nb_lignes)/2

	if taille_cellule<12:
		taille_cellule=12
	i, j = case
	return (i) * taille_cellule, (j) * taille_cellule


def pixel_vers_case(x,y,plateau):
	"""
	
	"""

	nb_colonnes=len(plateau[0])
	nb_lignes= len(plateau)

	taille_cellule=55-(nb_colonnes+nb_lignes)/2

	if taille_cellule<12:
		taille_cellule=12
		
	x1=(round(x/taille_cellule))
	y1=(round(y/taille_cellule))
	#print (x1,y1)
	return (x1,y1)





def charger(fichier):
	"""
	traduit un fichier en list de liste et verifie si il qu'il n'y ait que les charactère '#','>','.','*'
	fichier= chemin d'accès au fichier, un str
	ex: "pistes\map_mini.txt"
	ATTENTION: ne pas y mettre d'espace, faire attention au nom des fichier, si il y a des espace il faudrait y mettre des rawstring et flemme de chercher comment faire
	renvoie une list de liste si le fichier est compatible
	renvoie None sinon
	
	la liste de liste ressemble a ca:
	[['#', '#', '#', '#', '#', '#', '#', '#', '#', '#'],
	['#', '>', '.', '.', '.', '.', '.', '#', '#', '#'],
	['#', '>', '.', '.', '.', '.', '.', '#', '#', '#'],
	['#', '.', '.', '.', '.', '.', '.', '.', '#', '#'],
	['#', '#', '#', '#', '#', '.', '.', '.', '.', '#'],
	['#', '#', '#', '#', '.', '.', '.', '.', '.', '#'],
	['#', '#', '.', '.', '.', '.', '.', '.', '#', '#'],
	['#', '*', '*', '.', '.', '.', '#', '#', '#', '#'],
	['#', '*', '*', '.', '.', '.', '#', '#', '#', '#'],
	['#', '#', '#', '#', '#', '#', '#', '#', '#', '#']]
	"""
	file = open(str(fichier))
	r"fichiers fournis\fichiers fournis\maps-texte\map_mini.txt"
	#print (file.read())
	listfile=file.readlines()
	#print (list(file.read()))
	#print (listfile)
	chara=['#','>','.','*']
	for i in range (len(listfile)):
		listfile[i]=list(listfile[i])
		listfile[i].pop()
		for elem in listfile[i]:
			if elem not in chara:
				print ("fichier non compatible")
				return
	#print (listfile)
	return listfile



def je_veux_lire(plateau):
    """
    affiche le plateau sous forme de liste de liste de dico dans le terminal
    """
    for i in range(len(plateau)):
        print (plateau[i])
        print (" ")

#je_veux_lire(charger("pistes\map_mini.txt"))
#je_veux_lire(charger("pistes\map_test.txt"))
"""
def dessiner_plateau(file):
    ""
    dessine un plateau/une grille vide
    ""
    global taille_fenetre
    temp1=(len(file.readlines()[0])-2)
    temp2=len(file.readlines())
    grillex= taille_fenetre//(len(file.readlines()[0])-2)
    grilley= taille_fenetre//len(file.readlines())
    liste=[]
    ind=0 #indice pour dessiner le rectangle, le ind eme carré
    for i in range(13): #la longeure de plateau 
        for I in range(13):
            liste.append([I*grilley,i*grillex,(I+1)*grilley,(i+1)*grillex])
    for i in range(13): #la longeure de plateau 
        #print (plateau)
        for I in range(13):
                rectangle(liste[ind][0],liste[ind][1],liste[ind][2],liste[ind][3],"black","grey")
                #mise_a_jour()
                ind+=1

"""

"""
cree_fenetre(taille_fenetre, taille_fenetre)
dessiner_plateau(file)
"""

def fenetre(plateau):
	nb_colonnes=len(plateau[0])
	nb_lignes= len(plateau)
	
	taille_cellule=55-(nb_colonnes+nb_lignes)/2
	
	if taille_cellule<12:
		taille_cellule=12
	
	largeur_fenetre = (nb_colonnes-1) * taille_cellule
	hauteur_fenetre = (nb_lignes-1) * taille_cellule

	cree_fenetre(largeur_fenetre, hauteur_fenetre)

def dessine_grille(plateau):
	nb_colonnes=len(plateau[0])
	nb_lignes= len(plateau)
	
	taille_cellule=55-(nb_colonnes+nb_lignes)/2
	
	if taille_cellule<12:
		taille_cellule=12
	
	largeur_fenetre = (nb_colonnes-1) * taille_cellule
	hauteur_fenetre = (nb_lignes-1) * taille_cellule

	#cree_fenetre(largeur_fenetre, hauteur_fenetre)

	for i in range(nb_colonnes-1):
		ligne(i * taille_cellule, 0, i * taille_cellule, hauteur_fenetre,couleur="#0E1E0E")
	for j in range(nb_lignes-1):
		ligne(0, j * taille_cellule, largeur_fenetre, j * taille_cellule,couleur="#0E1E0E")

	

#dessine_grille(charger("pistes\map_mini.txt"))
#dessine_grille(charger("pistes\map_test.txt"))
#dessine_grille(charger("pistes\map1.txt"))
#dessine_grille(charger("pistes\map2.txt"))
#dessine_grille(charger("pistes\map3.txt"))



def affiche_voiture(piste,trajectoire):
	nb_colonnes=len(piste[1])
	nb_lignes= len(piste[0])

	taille_cellule=55-(nb_colonnes+nb_lignes)/2

	if taille_cellule<12:
		taille_cellule=12

	for elt in trajectoire:
		#print (elt)
		cercle(elt[0]*taille_cellule,elt[1]*taille_cellule,taille_cellule/2.5,couleur='purple', remplissage='purple')















def verif_collision_souple(debut,fin,piste):
    #print (debut, fin)
    check1=len(piste)
    check2=len(piste[1])
    lst=[fin[0],debut[0]]
    lst1=[fin[1],debut[1]]
    #print(lst)
    #print(check1,check2)
    for elt in lst:
        
        if elt >= check2 or elt <= 0 :
            return False
    for ELT in lst1:
        if ELT >= check1 or ELT <= 0 :
            return False
    if piste[fin[1]][fin[0]]=="#" or piste[debut[1]][debut[0]]=="#":
        return False
    else:
        return True


#print(verif_collision_souple((3,5), (5,5),charger("pistes\map_mini.txt") ))

def vitesse(trajectoire):
	if len(trajectoire)<2:
		return(0,0)
	else:
		dernier_p=trajectoire[-1]
		avant_dernier_p=trajectoire[-2]
		dx=dernier_p[0]-avant_dernier_p[0]
		dy=dernier_p[1]-avant_dernier_p[1]
	return (dx,dy)

def hexa(x):
    if x>255:
        x=255
    elif x<0:
        x=0
    y=hex(x)[2:]
    if len(y) < 2:
        y="0"+y
    return y
    

def vitesse_possible(trajectoire):
    speed=vitesse([trajectoire[-1],trajectoire[-2]])
    return int(sqrt((speed[0]**2)+(speed[1]**2)))

def affiche_voiture(piste,trajectoire):
    nb_colonnes=len(piste[1])
    nb_lignes= len(piste[0])

    taille_cellule=55-(nb_colonnes+nb_lignes)/2

    if taille_cellule<12:
        taille_cellule=12
    
    
    for i in range(len(trajectoire)-1):
        speed=vitesse([trajectoire[i],trajectoire[i+1]])
        #print (speed)
        hypo= int(sqrt((speed[0]**2)+(speed[1]**2)))
        temp=255-hypo*40
        r=hexa(255-temp)
        g=hexa(25)
        a=255-((hypo*3)//2)*50
        if a<20:
            a=20
            
        b=hexa(temp)
        """
        print(r)
        print(g)
        print(b)
        """
        
        
        
        
        
        
        
        
        #[2::]
        #color="#"+str(hex(50*hypo))[-1]+str(hex(50*hypo))[-2]+str(hex(50*hypo))[-1]+str(hex(50*hypo))[-2]+str(hex(50*hypo))[-1]+str(hex(50*hypo))[-2]
        color="#"+r+g+b
        x1,y1=trajectoire[i]
        x2,y2=trajectoire[i+1]
        ligne(x1*taille_cellule,y1*taille_cellule,x2*taille_cellule,y2*taille_cellule,epaisseur=5,couleur=color,tag="car")

    for elt in trajectoire:
        #print (elt)
        cercle(elt[0]*taille_cellule,elt[1]*taille_cellule,taille_cellule/2.65,couleur='black', remplissage='#63AAFF',tag="car")





"""
def verif_collision_strict(debut,fin,piste):
	""
	#le vecteur est séparé en x et en y, diviser le plus petit par le plus grand (peut être l'un par l'autre vu que il va sans dout falloir faire l'inverse)
	
	""
	rayon_cercle=50 #la taille des rayon des cercles de la fonction qui affiche les cercles
	speed=vitesse(debut,fin)
	maxi=max(speed[0],speed[1])
	mini=min(speed[0],speed[1])
	if speed[0]!=0 and speed[1]!=0:
		for i in range(maxi):
				for j in range(mini):
					pass
					
	
	
	if piste[fin[0]][fin[1]]=="#" or piste[debut[0]][debut[1]]=="#":
		return False
	else:
		return True

"""

def affiche_option(options,piste):
	nb_colonnes=len(piste)
	nb_lignes= len(piste[0])
	
	taille_cellule=55-(nb_colonnes+nb_lignes)/2
	
	if taille_cellule<12:
		taille_cellule=12
		
	for elt in options:
		cercle(elt[0]*taille_cellule,elt[1]*taille_cellule,taille_cellule/3,couleur='black', remplissage='cyan',tag="option")

def options_souple(trajectoire,piste):
    #nb_colonnes=len(piste)
    #nb_lignes= len(piste[0])
    
    #taille_cellule=55-(nb_colonnes+nb_lignes)/2
    
    #if taille_cellule<12:
    #	taille_cellule=12
        
        
    speed=vitesse(trajectoire)
    #print(speed)
    temp=[]
    for i in range(-1,2):
        for j in range(-1,2):
            #print (i,j)
            #print(((trajectoire[-1][0]+speed[0]+i),(trajectoire[-1][1]+speed[1]+j)))
            #print(verif_collision_souple(trajectoire[-1],((trajectoire[-1][0]+speed[0]+i),(trajectoire[-1][1]+speed[1]+j)),piste))
            if verif_collision_souple(trajectoire[-1],((trajectoire[-1][0]+speed[0]+i),(trajectoire[-1][1]+speed[1]+j)),piste):
                temp.append(((trajectoire[-1][0]+speed[0]+i),(trajectoire[-1][1]+speed[1]+j)))
    #print(temp)
                
    #if temp==[]:
    #    temp=False
    #for elt in temp:
    #	cercle(elt[0]*taille_cellule,elt[1]*taille_cellule,taille_cellule/3,couleur='black', remplissage='cyan')
    
    return temp
    


def afficher_piste(piste):
	nb_colonnes=len(piste)
	nb_lignes= len(piste[0])
	
	taille_cellule=55-(nb_colonnes+nb_lignes)/2
	
	if taille_cellule<12:
		taille_cellule=12
		
	x=taille_cellule/1.4
	y=x
	for i in range(len(piste)):
		for j in range(len(piste[0])):
			if piste[i][j] == '#':
				cercle(j*taille_cellule,i*taille_cellule,x,couleur='green', remplissage='green')
				  # Cercle vert pour les obstacles
			elif piste[i][j] == '*':
				cercle(j*taille_cellule,i*taille_cellule,x,couleur='gray', remplissage='gray')
				  # Cercle gris pour l'arrivée
			elif piste[i][j] == '>':
				cercle(j*taille_cellule,i*taille_cellule,x,couleur='yellow', remplissage='yellow')  # Cercle bleu pour le départ
			#else:
				#print('', end=' ')  # Espace vide pour les autres cases
		#print()  # Nouvelle ligne après chaque rangée



def action_souple(ev,plateau,trajectoire):
	nb_colonnes=len(plateau[0])
	nb_lignes= len(plateau)
	taille_cellule=55-(nb_colonnes+nb_lignes)/2

	if taille_cellule<12:
		taille_cellule=12
		
	temp=options_souple(trajectoire,plateau)
	hitbox=[]
	for elt in temp:
		hitbox.append(case_vers_pixel(elt,plateau))
	
	#print(ev)
	#print(hitbox)
	"""
	for i in range(int(0-(taille_cellule//2)),int((taille_cellule//2))):
		for j in range(int(0-(taille_cellule//2)),int((taille_cellule//2))):
			case=pixel_vers_case(abscisse(ev)+i, ordonnee(ev)+j,plateau)
			if case in temp: 
				trajectoire.append((int(case[0]),int(case[1])))
				#print(trajectoire)
				return trajectoire
	"""
	case=pixel_vers_case(abscisse(ev), ordonnee(ev),plateau)
	if case in temp: 
		trajectoire.append((int(case[0]),int(case[1])))
	#print(trajectoire)
	return trajectoire
	#print(trajectoire)


def depart(piste):
    
    lst=[]
    for i in range(len(piste)):
        for j in range(len(piste[0])):
            if piste[i][j] == '>':
                lst.append((j,i))
    return lst

def fin(piste):
    
    lst=[]
    for i in range(len(piste)):
        for j in range(len(piste[0])):
            if piste[i][j] == '*':
                lst.append((j,i))
    return lst

def choix_depart(piste,start,ev):
    nb_colonnes=len(piste)
    nb_lignes= len(piste[0])
    
    taille_cellule=55-(nb_colonnes+nb_lignes)/2
    
    if taille_cellule<12:
        taille_cellule=12
    """
    for elt in temp:
        hitbox.append(case_vers_pixel(elt,plateau))
    temp=options_souple(trajectoire,plateau)
    """
    temp=start
    trajectoire=[]
    hitbox=[]
    for elt in temp:
        hitbox.append(case_vers_pixel(elt,piste))
    case=pixel_vers_case(abscisse(ev), ordonnee(ev),piste)
    while case not in temp:
        case=pixel_vers_case(abscisse(ev), ordonnee(ev),piste)
        ev=attend_clic_gauche()
    trajectoire.append((int(case[0]),int(case[1])))
    trajectoire.append((int(case[0]),int(case[1])))
    return trajectoire



def ainext_souple_random(piste, trajectoire):
    lst=options_souple(trajectoire,piste)
    
    return choice(lst)


def aistart_random(piste):
    lst=depart(piste)
    a=choice(lst)
    return [a,a]



def ai_soupled(piste,trajectoire,logs,tour,optn,F):
    start=depart(piste)
    end=fin(piste)
    
        
    if tour == 1:
        t1=start.pop()
        trajectoire.append(t1)
        trajectoire.append(t1)
        optn=start
        return ai_souple(piste,trajectoire,logs,tour+1,optn,F)
        
    if trajectoire[-1] in end:
        win = True
        logs.append(trajectoire)
        return trajectoire, logs
    
    efface("car")
    affiche_voiture(piste,trajectoire)
    mise_a_jour()
    #sleep(0.5)
    ty1=type_ev(donne_ev())
    if ty1== 'Quitte':
        ferme_fenetre()
    
    if optn == []:
        optn=options_souple(trajectoire,piste)
    
    if optn ==[]:
        trajectoire.pop()
        optn=options_souple(trajectoire,piste)
        optn.pop()
        return ai_souple(piste,trajectoire,logs,tour-1,optn,F)
    
    if (len(trajectoire))>2:
        for elt in trajectoire:
            occurences=trajectoire.count(elt)
            if occurences>1:
                while elt in optn:
                    optn.remove(elt)
    
    next1=optn.pop()
    trajectoire.append(next1)
    return ai_souple(piste,trajectoire,logs,tour+1,optn,F)




def nbr_cases(piste):
    nbr=0
    for i in range(len(piste)):
        for j in range(len(piste[0])):
            if piste[i][j] == '.':
                nbr+=1
    return nbr




def ai_souple(piste,trajectoire,logs,tour,optn,F,start,end):
    #start=depart(piste)
    #end=fin(piste)
    #print(tour)
    
    if tour >F:
        #print(tour)
        return trajectoire, logs
    if tour == 1:
        for i in range(len(start)):
            t1=start.pop()
            trajectoire.append(t1)
            trajectoire.append(t1)
            optn=options_souple(trajectoire,piste)
            ia =ai_souple(piste,trajectoire,logs,tour+1,optn,F,start,end)
            
            return trajectoire, logs
    ""
    efface("car")
    affiche_voiture(piste,trajectoire)
    mise_a_jour()
    ""
    #sleep(0.5)
    ty1=type_ev(donne_ev())
    if ty1== 'Quitte':
        ferme_fenetre()
    
    #print(trajectoire[-1])
    #print(end)
    #print(trajectoire[-1] in end)
    if trajectoire[-1] in end:
        #return trajectoire, logs
        win = True
        logs.append(trajectoire)
        #print(trajectoire)
        return trajectoire, logs
    """
    if optn == []:
        trajectoire.pop()
        optn=options_souple(trajectoire,piste)
        optn.pop(0)
        tour-=1
    """
    if (len(trajectoire))>2:
        for elt in trajectoire:
            occurences=trajectoire.count(elt)
            if occurences>1:
                while elt in optn:
                    optn.remove(elt)
    
    #optn=options_souple(trajectoire,piste)
    traj=trajectoire.copy()
    traj2=trajectoire.copy()
    #print(trajectoire)
    #print(optn)
    if optn!=[]:
        #optn.reverse()
        optn = icare(optn,choice(end))
        #optn.sort(key=vitesse_possible([trajectoire[-1],()]))
        for elt in optn:
            next1=elt
            traj=trajectoire.copy()
            traj.append(next1)
            optn1=options_souple(traj,piste)
            ia = ai_souple(piste,traj,logs,tour+1,optn1,F,start,end)
            if ia[0][-1] in end:
                return ia
            
            
    return trajectoire, logs
    
def icare(current,objectif):
    lst=[]
    for i,elt in enumerate(current):
        x,y=abs(elt[0]-objectif[0]),abs(elt[1]-objectif[1])
        lst.append((x,y,i))
    lst.sort()
    for j in range(len(lst)):
        lst[j]=(lst[j][1],lst[j][0],lst[j][2])
    lst.sort()
    lst1=[]
    for elt in lst:
        lst1.append(current[elt[2]])
    return lst1
        
#print (icare([ (1,1), (1,2), (2,4), (3,5), (5,5) ],(3,4)))
    
    
    

def ai_souplea(piste,trajectoire,logs,tour,optn,F):
    start=depart(test)
    end=fin(test)
    print(trajectoire,"\n",
          logs,"\n",
          tour,"\n",
          optn,"\n",
          F)
    
    if tour == 1:
        t1=start.pop()
        trajectoire.append(t1)
        trajectoire.append(t1)
        return ai_souple(piste,trajectoire,logs,tour+1,optn,F)
    
    efface("car")
    affiche_voiture(piste,trajectoire)
    mise_a_jour()
    sleep(0.5)
    
    
    if optn==[]:
        optn=options_souple(trajectoire,test)
        
    
    
    if trajectoire[-1] in end:
        win = True
        logs.append(trajectoire)
        return trajectoire, logs
    """
    if F>=9:
        F=0
        trajectoire.pop()
        trajectoire.pop()
        optn=options_souple(trajectoire,test)
        optn.pop()
        optn.pop()
        return ai_souple(piste,trajectoire,logs,tour-2,optn,F)
    """
    """
    if optn == False:
        
        trajectoire.pop()
        trajectoire.pop()
        optn=options_souple(trajectoire,test)
        optn.pop(0)
        optn.pop(0)
        
        return ai_souple(piste,trajectoire,logs,tour,[],F)
    """
    if optn == False:
        optn=[]
    
    for i in range(len(optn)):
        newplace=optn.pop()
        traj=trajectoire.copy()
        trajectoire.append(newplace)
        ai_souple(piste,trajectoire,logs,tour+1,[],F)
        newplace=optn.pop(0)
        traj.append(newplace)
        ai_souple(piste,trajectoire,logs,tour+1,[],F)
    """
    for elt in optn:
        trajectoire.append(elt)
        ai_souple(piste,trajectoire,logs,tour+1,[],F)
    """

"""
test=charger("pistes\map_test.txt")
fenetre(test)
dessine_grille(test)
for g in range(10):
	ev = attend_ev()
	print(ev)
	b=pixel_vers_case(abscisse(ev), ordonnee(ev),test)
"""


##################################################"


    #ia souple chaque option
    #ai_souple(piste,trajectoire,logs,tour)



if __name__ == '__main__':
    
    ia_souple=False
    ia_random=False
    humain=True
    #test=charger("pistes\map_mini.txt")
    #test=charger("pistes\map_test.txt")
    #test=charger("pistes\map1.txt")
    #test=charger("pistes\map2.txt")
    test=charger("pistes\map3.txt")
    
    fenetre(test)
    afficher_piste(test)
    dessine_grille(test)
    
    start=depart(test)
    end=fin(test)
        
    if ia_souple:
        #test=charger("pistes\map_mini.txt")
        #test=charger("pistes\map_test.txt")
        #test=charger("pistes\map1.txt")
        #test=charger("pistes\map2.txt")
        #test=charger("pistes\map3.txt")
        
        
        #fenetre(test)
        #afficher_piste(test)
        #dessine_grille(test)
        nbr=(nbr_cases(test)*1.5)//1
        #start=depart(test)
        #end=fin(test)
        #print(nbr)
        opti=ai_souple(test,[],[],1,[],nbr,start,end)
        print (opti)
        
        print(opti[1])
        print(len(opti[1]))
        print(opti[1][0])
        opti[1].sort(key=len)
        affiche_voiture(test,opti[1][0])
        mise_a_jour()
        
        
        


    #ia souple random
    if ia_random:

        #[ (1,1), (1,2), (2,4), (3,5), (5,5) ]
        #trajectoire =[ (31, 8),(31, 8) ]
        logs=[]

        #test=charger("pistes\map_mini.txt")
        #test=charger("pistes\map_test.txt")
        #test=charger("pistes\map1.txt")
        #test=charger("pistes\map2.txt")
        #test=charger("pistes\map3.txt")
        
        #fenetre(test)
        """
        dessine_grille(test)
        afficher_piste(test)
        mise_a_jour()
        options_souple(trajectoire,test)
        mise_a_jour()
        #attend_clic_gauche()
        affiche_voiture(test,trajectoire)
        mise_a_jour()
        #je_veux_lire(test)

        ev = attend_ev()
        print(ev)
        ty = type_ev(ev)
        print(ev)
        if ty == 'Quitte':
            ferme_fenetre()
        elif ty == 'ClicGauche':
            pass
        """
        #start=depart(test)
        #end=fin(test)
        
        #afficher_piste(test)
        #dessine_grille(test)
        affiche_option(start,test)
        mise_a_jour()
        #ev=attend_ev()
        trajectoire= aistart_random(test)
        #trajectoire= choix_depart(test,start,ev)
        #trajectoire=[(33, 5), (45, 5)]
        efface_tout()
        
        afficher_piste(test)
        dessine_grille(test)
        affiche_voiture(test,trajectoire)
        #affiche_option(options_souple(trajectoire,test),test)
        #options_souple(trajectoire,test)
        
        ty = 'ClicGauche'
        #abscisse(ev), ordonnee(ev)
        a=0
        nbr_victoire=0
        win=False
        lose = False
        while nbr_victoire<13:
            win=False
            a+=1
            #if a !=1:
                #ev = ev()
            #print(ev)
            #b=pixel_vers_case(abscisse(ev), ordonnee(ev),test)
            #print (b)
            
            #ty = type_ev(ev)
            ty1=type_ev(donne_ev())
            #print (ev)
            #print (ty)
            if ty == 'Quitte' or ty1== 'Quitte':
                ferme_fenetre()
            elif ty == 'ClicGauche':
                trajectoire.append(ainext_souple_random(test,trajectoire))
                mise_a_jour()
                efface("car")
                efface("option")
                efface("score")
                """
                afficher_piste(test)
                dessine_grille(test)
                """
                affiche_voiture(test,trajectoire)
                texte(10, 10, ("score:"+str(a)),couleur="blue",tag="score")
                optn=options_souple(trajectoire,test)
                
                if optn == []:
                    lose = True
                    
                    trajectoire = aistart_random(test)
                    a=0
                else:
                    affiche_option(optn,test)
                #mise_a_jour()
                #attend_clic_gauche()
                #affiche_voiture(test,trajectoire)
                mise_a_jour()
                #je_veux_lire(test)

                #ev = attend_ev()
                #print(ev)
                #ty = type_ev(ev)
                #mise_a_jour()
                if trajectoire[-1] in end:
                    win = True
                    nbr_victoire+=1
                    logs.append(trajectoire)
                    trajectoire = aistart_random(test)
                    a=0
        for elt in logs:
            affiche_voiture(test,elt)
        mise_a_jour()
        logs.sort(key=len)
        je_veux_lire(logs[:10])






    #joueur souple
    if humain:

        #[ (1,1), (1,2), (2,4), (3,5), (5,5) ]
        #trajectoire =[ (31, 8),(31, 8) ]


        #test=charger("pistes\map_mini.txt")
        #test=charger("pistes\map_test.txt")
        #test=charger("pistes\map1.txt")
        #test=charger("pistes\map2.txt")
        #test=charger("pistes\map3.txt")
        #test=charger("pistes\map32.txt")
        
        #fenetre(test)
        """
        dessine_grille(test)
        afficher_piste(test)
        mise_a_jour()
        options_souple(trajectoire,test)
        mise_a_jour()
        #attend_clic_gauche()
        affiche_voiture(test,trajectoire)
        mise_a_jour()
        #je_veux_lire(test)

        ev = attend_ev()
        print(ev)
        ty = type_ev(ev)
        print(ev)
        if ty == 'Quitte':
            ferme_fenetre()
        elif ty == 'ClicGauche':
            pass
        """
        #start=depart(test)
        #end=fin(test)
        
        #afficher_piste(test)
        #dessine_grille(test)
        affiche_option(start,test)
        mise_a_jour()
        ev=attend_ev()
        trajectoire= choix_depart(test,start,ev)
        
        #trajectoire=[(33, 5), (45, 5)]
        efface_tout()
        dessine_grille(test)
        afficher_piste(test)
        affiche_voiture(test,trajectoire)
        #affiche_option(options_souple(trajectoire,test),test)
        #options_souple(trajectoire,test)
        
        ty = 'ClicGauche'
        #abscisse(ev), ordonnee(ev)
        a=0
        win=False
        lose = False
        while not win and not lose:
            
            a+=1
            if a !=1:
                ev = attend_ev()
            #print(ev)
            b=pixel_vers_case(abscisse(ev), ordonnee(ev),test)
            #print (b)
            ty = type_ev(ev)
            ty1=type_ev(donne_ev())
            #print (ev)
            #print (ty)
            if ty == 'Quitte' or ty1 == 'Quitte':
                ferme_fenetre()
            elif ty == 'ClicGauche':
                trajectoire=action_souple(ev,test,trajectoire)
                mise_a_jour()
                mise_a_jour()
                efface("car")
                efface("option")
                efface("score")
                #afficher_piste(test)
                #dessine_grille(test)
                affiche_voiture(test,trajectoire)
                optn=options_souple(trajectoire,test)
                if optn ==[]:
                    lose = True
                else:
                    affiche_option(optn,test)
                #mise_a_jour()
                #attend_clic_gauche()
                #affiche_voiture(test,trajectoire)
                mise_a_jour()
                #je_veux_lire(test)

                #ev = attend_ev()
                #print(ev)
                #ty = type_ev(ev)
                #mise_a_jour()
                if trajectoire[-1] in end:
                    win = True
        if win:
            texte(150,70, ("vous"), taille=100)
            texte(150,210, ("avez"), taille=100)
            texte(150, 350, ("gagné"), taille=100)
            mise_a_jour()
            attente(4)
            ferme_fenetre()
        if lose:
            texte(150,70, ("vous"), taille=100)
            texte(150,210, ("avez"), taille=100)
            texte(150, 350, ("perdu"), taille=100)
            mise_a_jour()
            attente(4)
            ferme_fenetre()
                

            
