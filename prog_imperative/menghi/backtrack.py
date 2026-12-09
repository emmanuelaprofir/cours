def backtrack(etat):
    if est_complet(etat): # condition d'arrêt
        return True
    for choix in candidats(etat): # boucle les possibilités
        if accepte(etat,choix): # elagage
            appliquer(etat,choix) # modifie l'état
            if backtrack(etat): # est ce que je continue
                return True
            annuler(etat,choix) # défaire les choix
    return False