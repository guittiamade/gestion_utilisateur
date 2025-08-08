from flask import Flask, render_template, request, url_for, session, redirect
from random import randint
app = Flask(__name__)
app.secret_key = "ca0d793b61a82c95c00fe18fa5fb148fa2a7baaf8e475b39e379253bbc90049a"

utilisateurs = [
    {"nom": "admin", "mdp": "1234"},
    {"nom": "marie", "mdp": "nsi"},
    {"nom": "paul", "mdp": "azerty"}
]

def recherche_utilisateur(nom_user, mot_de_passe):
    for utilisateur in utilisateurs:
        if utilisateur['nom'] == nom_user and utilisateur['mdp'] == mot_de_passe: 
            return utilisateur
    return None  

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/login", methods=["POST", "GET"])
def login():
    if request.method == "POST":
        donnees = request.form
        nom = donnees.get("nom")
        mdp = donnees.get("password")

        utilisateur = recherche_utilisateur(nom, mdp)

        if utilisateur:  # Vérifie si l'utilisateur existe
            print("Utilisateur trouvé")  
            session['nom_utilisateur'] = utilisateur['nom']  # ici on cree une clee pour la session
            print(session)
            return redirect(url_for("index"))  
        else:
            print("Utilisateur inconnu")
            return redirect(request.url)  # Redirige vers la même page si les identifiants sont incorrects

    if 'nom_utilisateur' in session:
        return redirect(url_for('index'))  

    return render_template("login.html")

@app.route("/traitement", methods=["POST"])
def traitement():
    donnees = request.form
    nom = donnees.get("nom")
    motdepass = donnees.get("password")

    if nom == "GUITTI":  
        return "Bienvenue GUITTI"
    else:
        return "Traitement des données en cours"
    

@app.route("/logout")
def logout():
    session.pop('nom_utilisateur', None)  # Supprime l'utilisateur de la session
    return redirect(url_for('login'))  # Redirige vers la page de connexion


@app.route("/formulaire")
def form():
    return render_template("formulaire.html")

@app.route("/jeu", methods=["POST", "GET"])
def jeu():
    if request.method== "POST":
        #traitement DES DONNES
        reponse = int(request.form.get('nombre'))
        if reponse== session['nb']:
            session['en_cours'] = False
            message = "Bravo, c'est gagné"
        elif reponse < session['nb']:
            message= "Non, c'est plus !"
        else:
            message= "Non, c'est moins"

        session['nb_essais']=session['nb_essais'] -1
        
        if session['nb_essais']== 0:
            session['en_cours'] = False   
            message= " c'est perdu !" 
        print(session)    
        return render_template('nombre-mystere.html',message=message)           
    else:
        #Affichage du formulaire
        nb_nombre= randint(0,100)
        session['nb']=nb_nombre # il faut memoriser les nombre mystere jusqu'a ce que l'utilisateur trouve la solution ou la valeur
        session['en_cours'] = True  # on ajoute à session une autre clé pour stocker le boolean si la partie est terminé ou non
        session['nb_essais']=10
        print(session)    
        return render_template('nombre-mystere.html')

if __name__ == "__main__":
    app.run(debug=True)
