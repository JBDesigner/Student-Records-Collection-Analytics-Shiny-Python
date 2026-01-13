from shiny import App, ui, render, reactive
import pandas as pd
import plotly.express as px

# Liste des types de travaux en Génie Civil
TYPES_TRAVAUX = [
    "Terrassement", "Fondations", "Gros œuvre", "Béton armé", 
    "Charpente métallique", "VRD", "Assainissement", "Voirie",
    "Ouvrage d'art", "Démolition"
]

# Liste des statuts de projet
STATUTS = ["En cours", "Terminé", "En attente", "Problème"]

app_ui = ui.page_fluid(
    ui.h2("🏗️ Application de suivi de projets - Génie Civil"),
    ui.layout_sidebar(
        ui.sidebar(
            ui.h3("📋 Nouveau relevé"),
            ui.input_text("projet", "Nom du projet", value=""),
            ui.input_text("localisation", "Localisation", value=""),
            ui.input_select("type_travaux", "Type de travaux", choices=TYPES_TRAVAUX),
            ui.input_numeric("surface", "Surface (m²)", value=0, min=0),
            ui.input_numeric("volume_beton", "Volume béton (m³)", value=0, min=0),
            ui.input_numeric("avancement", "Avancement (%)", value=0, min=0, max=100),
            ui.input_numeric("budget", "Budget (€)", value=0, min=0),
            ui.input_select("statut", "Statut", choices=STATUTS),
            ui.input_text("responsable", "Responsable chantier", value=""),
            ui.input_action_button("save", "Enregistrer", class_="btn-primary mt-2")
        ),
        ui.h3("📊 Tableau des projets"),
        ui.output_table("table"),

        ui.h3("📈 Statistiques globales"),
        ui.output_ui("stats"),

        ui.h3("🔧 Répartition par type de travaux"),
        ui.output_ui("plot_types"),

        ui.h3("📉 Avancement des projets"),
        ui.output_ui("plot_avancement")
    )
)

def server(input, output, session):
    data = reactive.Value(pd.DataFrame(columns=[
        "projet", "localisation", "type_travaux", "surface", 
        "volume_beton", "avancement", "budget", "statut", "responsable"
    ]))

    # -------------------------------
    # Enregistrer les données 
    # -------------------------------
    @reactive.Effect
    @reactive.event(input.save) 
    def save_data():
        # Création d'une nouvelle entrée
        new_entry = {
            "projet": input.projet() or "",
            "localisation": input.localisation() or "",
            "type_travaux": input.type_travaux() or "",
            "surface": input.surface() if input.surface() is not None else 0,
            "volume_beton": input.volume_beton() if input.volume_beton() is not None else 0,
            "avancement": input.avancement() if input.avancement() is not None else 0,
            "budget": input.budget() if input.budget() is not None else 0,
            "statut": input.statut() or "",
            "responsable": input.responsable() or ""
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
        return data() 

    # -------------------------------
    # Statistiques globales
    # -------------------------------
    @output
    @render.ui
    def stats():
        df = data()
        if df.empty:
            return ui.p("Aucune donnée enregistrée.")
        
        total_projets = len(df)
        budget_total = df['budget'].sum()
        surface_totale = df['surface'].sum()
        volume_total = df['volume_beton'].sum()
        avancement_moyen = df['avancement'].mean()
        projets_termines = len(df[df['statut'] == 'Terminé'])
        
        return ui.div(
            ui.tags.div(
                ui.tags.span(f"📁 Projets: {total_projets}", style="margin-right: 20px;"),
                ui.tags.span(f"✅ Terminés: {projets_termines}", style="margin-right: 20px;"),
                ui.tags.span(f"📐 Surface totale: {surface_totale:,.0f} m²", style="margin-right: 20px;"),
                style="margin-bottom: 10px;"
            ),
            ui.tags.div(
                ui.tags.span(f"🧱 Volume béton: {volume_total:,.0f} m³", style="margin-right: 20px;"),
                ui.tags.span(f"💰 Budget total: {budget_total:,.0f} €", style="margin-right: 20px;"),
                ui.tags.span(f"📊 Avancement moyen: {avancement_moyen:.1f}%"),
            )
        )

    # -------------------------------
    # Graphique par type de travaux
    # -------------------------------
    @output
    @render.ui 
    def plot_types():
        df = data()
        if df.empty:
            fig = px.pie(pd.DataFrame({'type_travaux': [], 'count': []}), 
                        names="type_travaux", values="count",
                        title="Répartition par type de travaux")
        else:
            type_counts = df['type_travaux'].value_counts().reset_index()
            type_counts.columns = ['type_travaux', 'count']
            fig = px.pie(type_counts, names="type_travaux", values="count",
                        title="Répartition par type de travaux")
        return ui.HTML(fig.to_html())

    # -------------------------------
    # Graphique d'avancement
    # -------------------------------
    @output
    @render.ui 
    def plot_avancement():
        df = data()
        if df.empty:
            fig = px.bar(pd.DataFrame({'projet': [], 'avancement': []}), 
                        x="projet", y="avancement",
                        title="Avancement des projets (%)")
        else:
            fig = px.bar(df, x="projet", y="avancement", color="statut",
                        title="Avancement des projets (%)",
                        color_discrete_map={
                            "En cours": "#3498db",
                            "Terminé": "#27ae60",
                            "En attente": "#f39c12",
                            "Problème": "#e74c3c"
                        })
            fig.update_layout(yaxis_range=[0, 100])
        return ui.HTML(fig.to_html()) 

app = App(app_ui, server)
