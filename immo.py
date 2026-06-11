import streamlit as st
import pandas as pd
import json
import os

# Fichier de données
FILE = "data.json"

# Charger données
def load_data():
    if os.path.exists(FILE):
        return pd.read_json(FILE)
    return pd.DataFrame(columns=["Nom", "Adresse", "Prix", "Surface", "Vendu"])

# Sauvegarder données
def save_data(df):
    df.to_json(FILE, orient="records", indent=4)

# Initialisation
df = load_data()

st.set_page_config(page_title="🏢 Immobilier Manager", layout="wide")
st.title("🏢 Gestion Immobilière")

# Sidebar menu
menu = st.sidebar.selectbox("Menu", [
    "📋 Voir les biens",
    "➕ Ajouter",
    "✏️ Modifier",
    "❌ Supprimer",
    "📊 Statistiques"
])

# 📋 AFFICHER
if menu == "📋 Voir les biens":
    st.subheader("Liste des biens")
    st.dataframe(df)

# ➕ AJOUTER
elif menu == "➕ Ajouter":
    st.subheader("Ajouter un bien")

    nom = st.text_input("Nom")
    adresse = st.text_input("Adresse")
    prix = st.number_input("Prix", 0)
    surface = st.number_input("Surface", 0)
    vendu = st.checkbox("Vendu")

    if st.button("Ajouter"):
        new_data = pd.DataFrame([{
            "Nom": nom,
            "Adresse": adresse,
            "Prix": prix,
            "Surface": surface,
            "Vendu": vendu
        }])

        df = pd.concat([df, new_data], ignore_index=True)
        save_data(df)
        st.success("✅ Bien ajouté !")

# ✏️ MODIFIER
elif menu == "✏️ Modifier":
    st.subheader("Modifier un bien")

    if not df.empty:
        index = st.selectbox("Choisir un bien", df.index)

        nom = st.text_input("Nom", df.loc[index, "Nom"])
        adresse = st.text_input("Adresse", df.loc[index, "Adresse"])
        prix = st.number_input("Prix", value=int(df.loc[index, "Prix"]))
        surface = st.number_input("Surface", value=int(df.loc[index, "Surface"]))
        vendu = st.checkbox("Vendu", value=bool(df.loc[index, "Vendu"]))

        if st.button("Modifier"):
            df.loc[index] = [nom, adresse, prix, surface, vendu]
            save_data(df)
            st.success("✅ Modifié !")
    else:
        st.warning("Aucun bien.")

# ❌ SUPPRIMER
elif menu == "❌ Supprimer":
    st.subheader("Supprimer un bien")

    if not df.empty:
        index = st.selectbox("Choisir un bien à supprimer", df.index)

        if st.button("Supprimer"):
            df = df.drop(index)
            save_data(df)
            st.success("🗑️ Supprimé !")
    else:
        st.warning("Aucun bien.")

# 📊 STATISTIQUES
elif menu == "📊 Statistiques":
    st.subheader("Statistiques")

    if not df.empty:
        col1, col2, col3 = st.columns(3)

        col1.metric("Total biens", len(df))
        col2.metric("Prix moyen", int(df["Prix"].mean()))
        col3.metric("Surface moyenne", int(df["Surface"].mean()))

        st.bar_chart(df["Prix"])
    else:
        st.warning("Pas de données.")