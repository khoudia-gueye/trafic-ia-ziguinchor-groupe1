import pandas as pd
import matplotlib
matplotlib.use("Agg")  # enregistre les images sans ouvrir de fenêtre
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("dataset_trafic.csv")
ordre_jours = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]
ordre_niveaux = ["Fluide", "Dense", "Embouteillé"]

print("── Aperçu ──")
print(df.describe(include="all").T[["count", "unique", "top", "mean"]])
print("\nValeurs manquantes :", df.isna().sum().sum())

# 1. Répartition des niveaux de trafic
plt.figure(figsize=(6, 4))
sns.countplot(data=df, x="niveau_trafic", order=ordre_niveaux,
              palette=["#55A868", "#DD8452", "#C44E52"])
plt.title("Répartition des niveaux de trafic")
plt.xlabel("Niveau"); plt.ylabel("Nombre d'observations")
plt.tight_layout(); plt.savefig("exp1_niveaux.png", dpi=150); plt.close()

# 2. Trafic moyen par heure (heures de pointe)
plt.figure(figsize=(9, 4))
df.groupby("heure")["nb_vehicules"].mean().plot(marker="o", color="#3B5BDB")
plt.title("Nombre moyen de véhicules par heure")
plt.xlabel("Heure"); plt.ylabel("Véhicules / heure")
plt.xticks(range(0, 24)); plt.grid(alpha=0.3)
plt.tight_layout(); plt.savefig("exp2_heures.png", dpi=150); plt.close()

# 3. Taux d'embouteillage par axe
taux = (df["niveau_trafic"].eq("Embouteillé").groupby(df["axe"]).mean() * 100).sort_values()
plt.figure(figsize=(7, 4))
taux.plot(kind="barh", color="#C44E52")
plt.title("Part d'embouteillages par axe (%)")
plt.xlabel("% d'observations en embouteillage")
plt.tight_layout(); plt.savefig("exp3_axes.png", dpi=150); plt.close()

# 4. Carte de chaleur jour x heure
pivot = df.pivot_table(values="nb_vehicules", index="jour", columns="heure", aggfunc="mean")
pivot = pivot.reindex(ordre_jours)
plt.figure(figsize=(11, 4))
sns.heatmap(pivot, cmap="YlOrRd")
plt.title("Trafic moyen selon le jour et l'heure")
plt.xlabel("Heure"); plt.ylabel("")
plt.tight_layout(); plt.savefig("exp4_heatmap.png", dpi=150); plt.close()

# Quelques chiffres clés pour le rapport
print("\n── Chiffres clés ──")
print("Heure la plus chargée :", df.groupby("heure")["nb_vehicules"].mean().idxmax(), "h")
print("Axe le plus embouteillé :", taux.idxmax(), f"({taux.max():.1f} %)")
print("Véhicules moyens, soleil vs pluie :")
print(df.groupby("meteo")["nb_vehicules"].mean().round(0))
print("\n✅ 4 graphiques enregistrés : exp1 à exp4 (.png)")
