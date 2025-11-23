from shiny import App, ui, render, reactive
import pandas as pd
import plotly.express as px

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

def server(input, output, session):
    # Stockage des données sous forme de DataFrame (plus stable)
    data = reactive.Value(pd.DataFrame(columns=["nom", "age", "note", "matiere"]))

    # -------------------------------
    # Enregistrer les données (avec @reactive.event pour déclencher uniquement sur clic)
    # -------------------------------
    @reactive.Effect
    @reactive.event(input.save)  # S'exécute uniquement à chaque clic sur "Enregistrer"
    def save_data():
        # Création d'une nouvelle entrée
        new_entry = {
            "nom": input.nom() or "",
            "age": input.age() if input.age() is not None else 0,
            "note": input.note() if input.note() is not None else 0,
            "matiere": input.matiere() or ""
        }
        
        # Ajout au DataFrame existant
        current_df = data.get()
        new_df = pd.concat([current_df, pd.DataFrame([new_entry])], ignore_index=True)
        data.set(new_df)

    # -------------------------------
    # Tableau des données
    # -------------------------------
    @output
    @render.table
    def table():
        return data()  # Retourne directement le DataFrame

    # -------------------------------
    # Statistiques descriptives
    # -------------------------------
    @output
    @render.text
    def stats():
        df = data()
        if df.empty:
            return "Aucune donnée enregistrée."
        return f"Moyenne des notes : {df['note'].mean():.2f}"

    # -------------------------------
    # Graphique des notes
    # -------------------------------
    @output
    @render.plot
    def plot():
        df = data()
        # Toujours retourner un objet plotly valide pour éviter les loaders bloqués
        if df.empty:
            # Histogramme vide si aucune donnée
            fig = px.histogram(pd.DataFrame({'note': []}), x="note", title="Distribution des notes")
        else:
            fig = px.histogram(df, x="note", title="Distribution des notes")
        return fig

app = App(app_ui, server)
