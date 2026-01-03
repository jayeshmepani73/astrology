def chara_karakas(planets):
    grahas = {k:v%30 for k,v in planets.items()
              if k not in ["Rahu","Ketu"]}

    ordered = sorted(grahas.items(), key=lambda x: x[1], reverse=True)

    names = [
        "Atmakaraka","Amatyakaraka","Bhratrikaraka",
        "Matrikaraka","Putrakaraka","Gnatikaraka","Darakaraka"
    ]

    return dict(zip(names, [g[0] for g in ordered]))
