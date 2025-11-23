from shiny import App, ui, render
import pandas as pd

# --- Interface utilisateur ---
app_ui = ui.page_fluid(
    ui.h2("Collecte et analyse de données"),
    
    ui.input_text("nom", "Ton nom"),
    ui.input_numeric("age", "Ton âge"),
    ui.input_action_button("save", "Enregistrer"),

    ui.hr(),
    ui.h3("Statistiques"),
    ui.output_text("resume")
)

# --- Partie serveur ---
def server(input, output, session):

    # dataset vide
    data = []

    @output
    @render.text
    def resume():
        if len(data) == 0:
            return "Aucune donnée enregistrée."
        
        df = pd.DataFrame(data)
        return f"Moyenne d'âge : {df['age'].mean():.2f}"

    @session.on_button_click("save")
    def _():
        data.append({"nom": input.nom(), "age": input.age()})

app = App(app_ui, server)
