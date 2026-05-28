"""
🌿 Biodiversity Equilibrium - Aplicación Web con Streamlit
Juego de estrategia en tiempo real sobre ecosistemas
"""

import streamlit as st
import sys
import os
from datetime import datetime
import time


# --- CONFIGURACIÓN DE RUTAS PARA STREAMLIT CLOUD ---
# Obtenemos la ruta absoluta donde está este archivo (la raíz del repo)
base_dir = os.path.dirname(os.path.abspath(__file__))
# La carpeta donde está el código real del juego
game_dir = os.path.join(base_dir, 'biodiversity-equilibrium')

# Añadimos la carpeta del juego al path para que Python encuentre 'src' y 'scenarios'
if game_dir not in sys.path:
    sys.path.insert(0, game_dir)

# Ahora ya podemos importar correctamente desde scenarios o src
# Importamos la función principal de nuestro escenario
from scenarios.bee_hive_scenario import run_scenario # Asumiendo que la función se llama así

# --- CONFIGURACIÓN DE PÁGINA ---
st.set_page_config(
    page_title="🌿 Biodiversity Equilibrium",
    page_icon="🦋",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilos personalizados
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #2E7D32;
        text-align: center;
        font-weight: bold;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .status-balanced {
        background-color: #C8E6C9;
        padding: 10px;
        border-radius: 5px;
        border-left: 5px solid #4CAF50;
    }
    .status-unbalanced {
        background-color: #FFF9C4;
        padding: 10px;
        border-radius: 5px;
        border-left: 5px solid #FFC107;
    }
    .status-critical {
        background-color: #FFCDD2;
        padding: 10px;
        border-radius: 5px;
        border-left: 5px solid #F44336;
    }
    .species-card {
        background-color: #f5f5f5;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
        border-left: 4px solid #4CAF50;
    }
</style>
""", unsafe_allow_html=True)

# Inicializar estado de sesión
if 'ecosystem' not in st.session_state:
    st.session_state.ecosystem = None
if 'game_started' not in st.session_state:
    st.session_state.game_started = False
if 'ticks' not in st.session_state:
    st.session_state.ticks = 0
if 'unlocked_species' not in st.session_state:
    st.session_state.unlocked_species = []
if 'extinctions' not in st.session_state:
    st.session_state.extinctions = []
if 'tutorial_shown' not in st.session_state:
    st.session_state.tutorial_shown = False

# Funciones auxiliares
def create_species(species_id: str) -> Species:
    """Factory para crear especies"""
    templates = {
        "bee_colony": Species(
            id="bee_colony",
            name="🐝 Abejas Melíferas",
            trophic_level=TrophicLevel.PRIMARY_CONSUMER,
            base_population=50,
            max_population=500,
            reproduction_rate=0.12,
            mortality_rate=0.06,
            mobility=0.6,
            special_ability="Polinización: Aumenta reproducción de plantas"
        ),
        "wildflowers": Species(
            id="wildflowers",
            name="🌻 Flores Silvestres",
            trophic_level=TrophicLevel.PRODUCER,
            base_population=200,
            max_population=1000,
            reproduction_rate=0.15,
            mortality_rate=0.08,
            special_ability="Fuente de néctar para polinizadores"
        ),
        "oak_tree": Species(
            id="oak_tree",
            name="🌳 Roble",
            trophic_level=TrophicLevel.PRODUCER,
            base_population=20,
            max_population=200,
            reproduction_rate=0.05,
            mortality_rate=0.03,
            special_ability="Provee hábitat para 200+ especies"
        ),
        "butterfly": Species(
            id="butterfly",
            name="🦋 Mariposa Monarca",
            trophic_level=TrophicLevel.PRIMARY_CONSUMER,
            base_population=30,
            max_population=300,
            reproduction_rate=0.14,
            mortality_rate=0.09,
            mobility=0.8,
            special_ability="Polinización de larga distancia"
        ),
        "ladybug": Species(
            id="ladybug",
            name="🐞 Mariquita",
            trophic_level=TrophicLevel.SECONDARY_CONSUMER,
            base_population=40,
            max_population=400,
            reproduction_rate=0.16,
            mortality_rate=0.08,
            prey_ids=["aphid"],
            special_ability="Control biológico de plagas"
        ),
        "aphid": Species(
            id="aphid",
            name="🐛 Pulgón",
            trophic_level=TrophicLevel.PRIMARY_CONSUMER,
            base_population=80,
            max_population=800,
            reproduction_rate=0.25,
            mortality_rate=0.12,
            special_ability="Indicador de desequilibrio"
        ),
        "spider": Species(
            id="spider",
            name="🕷️ Araña de Jardín",
            trophic_level=TrophicLevel.SECONDARY_CONSUMER,
            base_population=25,
            max_population=250,
            reproduction_rate=0.1,
            mortality_rate=0.07,
            prey_ids=["butterfly", "aphid"],
            special_ability="Red trófica secundaria"
        ),
        "hummingbird": Species(
            id="hummingbird",
            name="🐦 Colibrí",
            trophic_level=TrophicLevel.SECONDARY_CONSUMER,
            base_population=15,
            max_population=150,
            reproduction_rate=0.08,
            mortality_rate=0.05,
            mobility=0.95,
            prey_ids=["butterfly"],
            special_ability="Polinizador aéreo de alta eficiencia"
        ),
        "fungus": Species(
            id="fungus",
            name="🍄 Hongos Micorrízicos",
            trophic_level=TrophicLevel.DECOMPOSER,
            base_population=60,
            max_population=600,
            reproduction_rate=0.2,
            mortality_rate=0.1,
            special_ability="Recicla nutrientes del suelo"
        ),
        "grass": Species(
            id="grass",
            name="🌿 Hierba",
            trophic_level=TrophicLevel.PRODUCER,
            base_population=300,
            max_population=1500,
            reproduction_rate=0.2,
            mortality_rate=0.1,
            special_ability="Base alimenticia para herbívoros"
        ),
        "rabbit": Species(
            id="rabbit",
            name="🐰 Conejo",
            trophic_level=TrophicLevel.PRIMARY_CONSUMER,
            base_population=25,
            max_population=250,
            reproduction_rate=0.18,
            mortality_rate=0.1,
            prey_ids=["grass"],
            special_ability="Dispersor de semillas"
        ),
        "fox": Species(
            id="fox",
            name="🦊 Zorro",
            trophic_level=TrophicLevel.TERTIARY_CONSUMER,
            base_population=5,
            max_population=50,
            reproduction_rate=0.05,
            mortality_rate=0.03,
            prey_ids=["rabbit"],
            special_ability="Depredador tope - regula poblaciones"
        )
    }
    return templates.get(species_id)


def start_game():
    """Inicializa un nuevo juego"""
    st.session_state.ecosystem = Ecosystem("Mi Ecosistema")
    st.session_state.game_started = True
    st.session_state.ticks = 0
    st.session_state.extinctions = []
    
    # Añadir especies iniciales
    bee = create_species("bee_colony")
    flowers = create_species("wildflowers")
    grass = create_species("grass")
    
    st.session_state.ecosystem.add_species(bee)
    st.session_state.ecosystem.add_species(flowers)
    st.session_state.ecosystem.add_species(grass)
    
    # Desbloquear especies iniciales
    st.session_state.unlocked_species = ["bee_colony", "wildflowers", "grass", 
                                          "oak_tree", "butterfly", "aphid"]


def simulate_tick():
    """Ejecuta un tick de simulación"""
    if st.session_state.ecosystem:
        st.session_state.ecosystem.simulate_tick(dt=1.0)
        st.session_state.ticks += 1
        
        # Verificar extinciones
        current_extinctions = len(st.session_state.ecosystem.extinctions)
        if current_extinctions > len(st.session_state.extinctions):
            st.session_state.extinctions = st.session_state.ecosystem.extinctions.copy()


def add_species_to_ecosystem(species_id: str):
    """Añade una especie al ecosistema"""
    if species_id in st.session_state.unlocked_species:
        if species_id not in st.session_state.ecosystem.species:
            species = create_species(species_id)
            if species:
                st.session_state.ecosystem.add_species(species)
                return True
    return False


def unlock_species(species_id: str):
    """Desbloquea una especie"""
    if species_id not in st.session_state.unlocked_species:
        st.session_state.unlocked_species.append(species_id)


# Header principal
st.markdown('<h1 class="main-header">🌿 Biodiversity Equilibrium 🦋</h1>', unsafe_allow_html=True)
st.markdown("### Un juego de estrategia sobre ecosistemas y biodiversidad")
st.markdown("---")

# Sidebar - Menú lateral
with st.sidebar:
    st.header("🎮 Menú")
    
    if not st.session_state.game_started:
        if st.button("🚀 Iniciar Nueva Partida", use_container_width=True):
            start_game()
            st.rerun()
    else:
        if st.button("🔄 Simular Tick", use_container_width=True):
            simulate_tick()
            st.rerun()
        
        if st.button("🔄 Simular 10 Ticks", use_container_width=True):
            for _ in range(10):
                simulate_tick()
            st.rerun()
        
        if st.button("❌ Reiniciar Partida", use_container_width=True):
            st.session_state.game_started = False
            st.session_state.ecosystem = None
            st.rerun()
    
    st.markdown("---")
    st.info("""
    **Objetivo del juego:**
    Crea un ecosistema equilibrado con alta biodiversidad. 
    Evita extinciones y sobrepoblaciones.
    """)
    
    if st.session_state.game_started:
        st.metric("Ticks transcurridos", st.session_state.ticks)

# Contenido principal
if not st.session_state.game_started:
    # Pantalla de inicio
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.image("https://images.unsplash.com/photo-1500829243541-74b677fecc2a?w=800", 
                 caption="🌿 Bienvenido a Biodiversity Equilibrium",
                 use_column_width=True)
        
        st.markdown("""
        ## ¿Cómo jugar?
        
        **Biodiversity Equilibrium** es un juego de estrategia en tiempo real donde gestionas un ecosistema.
        
        ### 🎯 Objetivos:
        - 📈 **Aumentar la biodiversidad**: Añade diferentes especies
        - ⚖️ **Mantener el equilibrio**: Evita sobrepoblaciones
        - ❌ **Prevenir extinciones**: Cada extinción penaliza tu puntuación
        - 🌱 **Crear cadenas tróficas**: Conecta productores, consumidores y descomponedores
        
        ### 🦋 Especies disponibles:
        - **Productores**: Plantas, árboles, hierbas
        - **Consumidores primarios**: Abejas, mariposas, conejos
        - **Consumidores secundarios**: Mariquitas, arañas, colibrís
        - **Depredadores tope**: Zorros
        - **Descomponedores**: Hongos
        
        ### 📊 Índices de biodiversidad:
        El juego calcula automáticamente:
        - **Índice de Margalef**: Riqueza específica
        - **Índice de Shannon**: Diversidad considerando abundancia
        - **Índice de Simpson**: Probabilidad de encontrar especies diferentes
        - **Equitatividad**: Distribución uniforme de especies
        
        ¡Haz clic en **"Iniciar Nueva Partida"** para comenzar!
        """)
else:
    # Juego en curso
    ecosystem = st.session_state.ecosystem
    
    # Calcular métricas
    metrics = ecosystem.calculate_biodiversity_metrics()
    balance = ecosystem.check_ecological_balance()
    score = ecosystem.get_score()
    
    # Mostrar estado del equilibrio
    status_colors = {
        "BALANCED": "✅ EQUILIBRADO",
        "UNBALANCED": "⚠️ DESEQUILIBRADO",
        "CRITICAL": "🚨 CRÍTICO",
        "EXTINCTION": "💀 EXTINCIÓN"
    }
    
    status_class = {
        "BALANCED": "status-balanced",
        "UNBALANCED": "status-unbalanced",
        "CRITICAL": "status-critical",
        "EXTINCTION": "status-critical"
    }
    
    status_display = status_colors.get(balance['status'], balance['status'])
    status_css = status_class.get(balance['status'], "status-balanced")
    
    st.markdown(f'<div class="{status_css}"><h3>Estado: {status_display}</h3></div>', 
                unsafe_allow_html=True)
    
    # Métricas principales en columnas
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric(
            label="📊 Margalef",
            value=f"{metrics['margalef']:.2f}",
            help="Mide la riqueza específica"
        )
    
    with col2:
        st.metric(
            label="🌈 Shannon",
            value=f"{metrics['shannon']:.2f}",
            help="Índice de diversidad"
        )
    
    with col3:
        st.metric(
            label="🎯 Simpson",
            value=f"{metrics['simpson']:.2f}",
            help="Probabilidad de especies diferentes"
        )
    
    with col4:
        st.metric(
            label="⚖️ Equitatividad",
            value=f"{metrics['evenness']:.2f}",
            help="Distribución uniforme"
        )
    
    with col5:
        st.metric(
            label="🏆 Puntuación",
            value=f"{score:.0f}",
            delta=f"{len(ecosystem.extinctions)} extinciones"
        )
    
    st.markdown("---")
    
    # Dos columnas principales
    col_left, col_right = st.columns([2, 1])
    
    with col_left:
        st.subheader("🦋 Especies en el Ecosistema")
        
        if ecosystem.species:
            for sp_id, species in ecosystem.species.items():
                status_icon = "✅"
                if species.is_endangered():
                    status_icon = "⚠️"
                if species.is_extinct():
                    status_icon = "❌"
                
                pop_percentage = (species.base_population / species.max_population * 100) if species.max_population > 0 else 0
                
                with st.expander(f"{status_icon} {species.name} ({species.base_population}/{species.max_population})"):
                    st.write(f"**Rol:** {species.ecological_role()}")
                    st.write(f"**Habilidad:** {species.special_ability}")
                    st.write(f"**Tasa reproducción:** {species.reproduction_rate:.2f}")
                    st.write(f"**Tasa mortalidad:** {species.mortality_rate:.2f}")
                    
                    if species.prey_ids:
                        st.write(f"**Presas:** {', '.join(species.prey_ids)}")
                    if species.predator_ids:
                        st.write(f"**Depredadores:** {', '.join(species.predator_ids)}")
                    if species.mutualistic_ids:
                        st.write(f"**Mutualismo con:** {', '.join(species.mutualistic_ids)}")
                    
                    st.progress(min(pop_percentage / 100, 1.0))
                    st.caption(f"{pop_percentage:.1f}% de capacidad máxima")
        else:
            st.warning("No hay especies en el ecosistema")
        
        # Alertas
        if balance['warnings']:
            st.markdown("---")
            st.subheader("⚠️ Alertas")
            for warning in balance['warnings']:
                if warning['type'] == 'OVERPOPULATION':
                    st.error(f"📊 {warning['message']}")
                elif warning['type'] == 'ENDANGERED':
                    st.warning(f"⚠️ {warning['message']}")
                elif warning['type'] == 'EXTINCTION':
                    st.critical(f"💀 {warning['message']}")
                elif warning['type'] == 'INCOMPLETE_FOOD_WEB':
                    st.info(f"ℹ️ {warning['message']}")
    
    with col_right:
        st.subheader("➕ Añadir Especies")
        
        # Especies desbloqueadas
        available_species = [
            ("oak_tree", "🌳 Roble", "Productor"),
            ("butterfly", "🦋 Mariposa", "Consumidor primario"),
            ("ladybug", "🐞 Mariquita", "Consumidor secundario"),
            ("aphid", "🐛 Pulgón", "Consumidor primario"),
            ("spider", "🕷️ Araña", "Consumidor secundario"),
            ("hummingbird", "🐦 Colibrí", "Consumidor secundario"),
            ("fungus", "🍄 Hongos", "Descomponedor"),
            ("rabbit", "🐰 Conejo", "Consumidor primario"),
            ("fox", "🦊 Zorro", "Depredador tope")
        ]
        
        for sp_id, sp_name, sp_role in available_species:
            if sp_id in st.session_state.unlocked_species:
                in_ecosystem = sp_id in ecosystem.species
                if st.button(f"{sp_name}" + (" ✅" if in_ecosystem else ""), 
                            key=f"add_{sp_id}",
                            disabled=in_ecosystem,
                            use_container_width=True):
                    if add_species_to_ecosystem(sp_id):
                        st.success(f"{sp_name} añadida!")
                        st.rerun()
            else:
                # Especie bloqueada - mostrar con candado
                st.button(f"🔒 {sp_name} (Bloqueado)", 
                         disabled=True,
                         use_container_width=True)
        
        st.markdown("---")
        st.subheader("📊 Estadísticas")
        st.write(f"**Especies totales:** {metrics['species_richness']}")
        st.write(f"**Individuos totales:** {metrics['total_individuals']}")
        st.write(f"**Extinciones:** {len(st.session_state.extinctions)}")
        
        # Condiciones para desbloquear
        if metrics['species_richness'] >= 3 and "ladybug" not in st.session_state.unlocked_species:
            unlock_species("ladybug")
            st.success("🔓 ¡Nueva especie desbloqueada: Mariquita!")
        
        if metrics['species_richness'] >= 4 and "spider" not in st.session_state.unlocked_species:
            unlock_species("spider")
            st.success("🔓 ¡Nueva especie desbloqueada: Araña!")
        
        if metrics['species_richness'] >= 5 and "fungus" not in st.session_state.unlocked_species:
            unlock_species("fungus")
            st.success("🔓 ¡Nueva especie desbloqueada: Hongos!")
        
        if "rabbit" in ecosystem.species and "fox" not in st.session_state.unlocked_species:
            unlock_species("fox")
            st.success("🔓 ¡Nueva especie desbloqueada: Zorro!")
        
        if "hummingbird" not in st.session_state.unlocked_species and metrics['margalef'] > 1.0:
            unlock_species("hummingbird")
            st.success("🔓 ¡Nueva especie desbloqueada: Colibrí!")
        
        # Tutorial rápido
        if not st.session_state.tutorial_shown:
            st.markdown("---")
            with st.expander("📖 Tutorial Rápido"):
                st.markdown("""
                ### Consejos para empezar:
                
                1. **Comienza con productores**: Añade árboles y hierbas
                2. **Añade polinizadores**: Mariposas y abejas ayudan a las plantas
                3. **Controla plagas**: Las mariquitas comen pulgones
                4. **Crea cadenas tróficas**: Conecta presas y depredadores
                5. **Monitoriza alertas**: Presta atención a sobrepoblaciones
                
                ### Estrategias avanzadas:
                
                - **Mutualismo**: Algunas especies se benefician mutuamente
                - **Control biológico**: Depredadores controlan plagas
                - **Diversidad = Estabilidad**: Más especies = ecosistema más resistente
                
                ¡Experimenta y encuentra el equilibrio!
                """)
            st.session_state.tutorial_shown = True
    
    # Gráfico de poblaciones (si hay historial)
    st.markdown("---")
    st.subheader("📈 Evolución de Poblaciones")
    
    if ecosystem.population_history:
        # Agrupar historial por especie
        from collections import defaultdict
        history_by_species = defaultdict(list)
        
        for snapshot in ecosystem.population_history[-50:]:  # Últimos 50 registros
            history_by_species[snapshot.species_id].append(snapshot.population)
        
        # Crear dataframe para gráfico
        import pandas as pd
        
        # Encontrar el máximo longitud
        max_len = max(len(v) for v in history_by_species.values()) if history_by_species else 0
        
        if max_len > 0:
            chart_data = {}
            for sp_id, pops in history_by_species.items():
                # Rellenar con ceros si es necesario
                while len(pops) < max_len:
                    pops.insert(0, 0)
                chart_data[ecosystem.species[sp_id].name if sp_id in ecosystem.species else sp_id] = pops
            
            df = pd.DataFrame(chart_data)
            st.line_chart(df)
    
    # Reporte detallado
    with st.expander("📋 Ver Reporte Detallado"):
        st.text(ecosystem.generate_report())

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666;">
    <p>🌿 <strong>Biodiversity Equilibrium</strong> - Un juego educativo sobre ecología</p>
    <p>Inspirado en teorías ecológicas reales: Índice de Margalef, Janzen-Connell, Control Biológico</p>
</div>
""", unsafe_allow_html=True)
