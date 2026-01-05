{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "86a3b81c-1bb5-4170-816b-9dc8f90dc5d7",
   "metadata": {},
   "outputs": [],
   "source": [
    "from pymongo import MongoClient\n",
    "import pandas as pd\n",
    "import matplotlib.pyplot as plt\n",
    "import seaborn as sns\n",
    "import os\n",
    "\n",
    "# Connexion MongoDB Atlas\n",
    "# mongodb+srv://nicekod:mongodb@clusterrecomtech.nvzpkyx.mongodb.net/\n",
    "MONGO_URI = os.environ.get(\"MONGO_URI\", \"mongodb+srv://nicekod:mongodb@clusterrecomtech.mongodb.net/recomtech?retryWrites=true&w=majority\")\n",
    "client = MongoClient(MONGO_URI)\n",
    "db = client[\"recomtech\"]\n",
    "films_col = db[\"films\"]\n",
    "\n",
    "data = []\n",
    "for film in films_col.find():\n",
    "    for avis in film.get(\"avis\", []):\n",
    "        data.append({\n",
    "            \"titre\": film[\"titre\"],\n",
    "            \"utilisateur\": avis[\"utilisateur\"],\n",
    "            \"note\": avis[\"note\"],\n",
    "            \"commentaire\": avis[\"commentaire\"]\n",
    "        })\n",
    "\n",
    "df = pd.DataFrame(data)\n",
    "print(df.head())\n",
    "\n",
    "# Statistiques descriptives\n",
    "stats_film = df.groupby(\"titre\")['note'].agg(['mean','median','std','count'])\n",
    "print(stats_film)\n",
    "\n",
    "# Histogramme global\n",
    "plt.figure(figsize=(6,4))\n",
    "sns.histplot(df['note'], bins=5, kde=False, color='skyblue')\n",
    "plt.title(\"Distribution globale des notes\")\n",
    "plt.xlabel(\"Note\")\n",
    "plt.ylabel(\"Nombre d'avis\")\n",
    "plt.show()\n",
    "\n",
    "# Boxplot par film\n",
    "plt.figure(figsize=(8,5))\n",
    "sns.boxplot(x=\"titre\", y=\"note\", data=df, palette=\"Set2\")\n",
    "plt.title(\"Répartition des notes par film\")\n",
    "plt.show()\n",
    "\n",
    "# Recommandations\n",
    "top_notes = stats_film.sort_values('mean', ascending=False).head(3)\n",
    "top_comments = df.groupby(\"titre\")['commentaire'].count().sort_values(ascending=False).head(3)\n",
    "\n",
    "print(\"\\nTop 3 films par moyenne des notes :\")\n",
    "print(top_notes)\n",
    "print(\"\\nTop 3 films les plus commentés :\")\n",
    "print(top_comments)\n"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.12.5"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
