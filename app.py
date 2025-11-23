from shiny import App, ui, render, reactive
import pandas as pd
import plotly.express as px

# -------------------------------
# Interface utilisateur (UI)
# -------------------------------
app_ui = ui.page_fluid(
    ui.h2("Application de collecte et d'analyse de données scolaires"),
    ui.layout_sidebar(
        ui.sidebar(
            ui.h3("Formulaire de saisie"),
            ui.input_text("nom", "Nom de l'élève", value=""),
            ui.input_numeric("age", "Âge", value=0),
            ui.input_numeric("note", "Note", value=0),
            ui.input_text("matiere", "Matière", value=""),
            ui.input_action_button("save", "Enregistrer", class_="btn-primary mt-2")
        ),
        ui.h3("Tableau des données"),
        ui.output_table("table"),

        ui.h3("Statistiques descriptives"),
        ui.output_text("stats"),

        ui.h3("Distribution des notes"),
        ui.output_plot("plot")
    )
)

# -------------------------------
# Logique (Server)
# -------------------------------
def server(input, output, session):

    # Liste pour stocker les données (utiliser reactive pour la réactivité)
    data = reactive.Value([])

    # --------------------------------
    # Enregistrer les données
    # --------------------------------
    @reactive.Effect
    def _():
        if input.save() > 0:
            current_data = data.get()
            current_data.append({
                "nom": input.nom(),
                "age": input.age(),
                "note": input.note(),
                "matiere": input.matiere()
            })
            data.set(current_data)

    # --------------------------------
    # Tableau des données
    # --------------------------------
    @output
    @render.table
    def table():
        current_data = data.get()
        if len(current_data) == 0:
            return pd.DataFrame(columns=["nom", "age", "note", "matiere"])
        return pd.DataFrame(current_data)

    # --------------------------------
    # Statistiques descriptives
    # --------------------------------
    @output
    @render.text
    def stats():
        current_data = data.get()
        if len(current_data) == 0:
            return "Aucune donnée enregistrée."
        df = pd.DataFrame(current_data)
        return f"Moyenne des notes : {df['note'].mean():.2f}"

    # --------------------------------
    # Graphique des notes
    # --------------------------------
    @output
    @render.plot
    def plot():
        current_data = data.get()
        if len(current_data) == 0:
            return None
        df = pd.DataFrame(current_data)
        fig = px.histogram(df, x="note", title="Distribution des notes")
        return fig

# -------------------------------
# App
# -------------------------------
app = App(app_ui, server)
