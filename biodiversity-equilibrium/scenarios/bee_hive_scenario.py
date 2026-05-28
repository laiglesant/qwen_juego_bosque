"""
Biodiversity Equilibrium - Escenario Tutorial: El Panal Dorado

Este escenario introduce al jugador en las mecánicas básicas del juego
a través de la gestión de una colonia de abejas.

Objetivos didácticos:
- Entender el ciclo de recursos
- Aprender sobre polinización y mutualismo
- Gestionar crecimiento poblacional sin sobrepoblar
- Mantener biodiversidad mientras se expande la colonia
"""
import sys
import os

from src.core.ecosystem_engine import (
    Ecosystem, Species, TrophicLevel, BiodiversityCalculator
)
from dataclasses import dataclass
from typing import List, Optional
from enum import Enum


class ScenarioPhase(Enum):
    """Fases del escenario"""
    SETUP = 1           # Configuración inicial
    EXPANSION = 2       # Crecimiento de la colonia
    POLLINATION = 3     # Polinización activa
    BALANCE = 4         # Búsqueda de equilibrio
    ENDGAME = 5         # Evaluación final


@dataclass
class ScenarioObjective:
    """Objetivo del escenario"""
    name: str
    description: str
    is_completed: bool = False
    completion_value: float = 0.0
    target_value: float = 0.0


class BeeHiveScenario:
    """
    Escenario: El Panal Dorado
    
    Historia: Has sido elegido como el espíritu guardián de un nuevo enjambre
    de abejas melíferas. Tu misión es establecer una colonia próspera que no solo
    sobreviva, sino que contribuya a la biodiversidad del bosque templado.
    
    Pero recuerda: una colonia exitosa no es la que más crece, sino la que mejor
    se integra en su ecosistema.
    """
    
    def __init__(self):
        self.name = "El Panal Dorado"
        self.phase = ScenarioPhase.SETUP
        self.ecosystem = Ecosystem("Valle de las Flores")
        self.ticks = 0
        self.max_ticks = 100  # Duración del escenario
        
        # Recursos del jugador
        self.hive_level = 1
        self.hive_capacity = 500
        self.pollination_progress = 0.0  # 0-100%
        self.biodiversity_achieved = 0.0
        
        # Objetivos
        self.objectives: List[ScenarioObjective] = []
        self._setup_objectives()
        
        # Estado de tutoriales
        self.tutorials_shown: set = set()
        
        # Especies desbloqueadas
        self.unlocked_species: List[str] = ["bee_colony"]
        
        # Inicializar escenario
        self._initialize_scenario()
    
    def _setup_objectives(self):
        """Configura los objetivos del escenario"""
        self.objectives = [
            ScenarioObjective(
                name="Primeros Pasos",
                description="Establece tu colonia con al menos 100 abejas",
                target_value=100.0
            ),
            ScenarioObjective(
                name="Crecimiento Sostenible",
                description="Alcanza 500 abejas sin sobrepoblar",
                target_value=500.0
            ),
            ScenarioObjective(
                name="Polinizador Novato",
                description="Poliniza el 30% de la flora local",
                target_value=30.0
            ),
            ScenarioObjective(
                name="Equilibrio Ecológico",
                description="Mantén un índice de Margalef > 1.5",
                target_value=1.5
            ),
            ScenarioObjective(
                name="Maestro de la Biodiversidad",
                description="Completa el ecosistema con 8+ especies",
                target_value=8.0
            ),
            ScenarioObjective(
                name="Guardián del Equilibrio",
                description="Termina el escenario sin extinciones",
                target_value=1.0
            )
        ]
    
    def _initialize_scenario(self):
        """Inicializa el estado del escenario"""
        # Crear especie principal: Colonia de Abejas
        bee_colony = Species(
            id="bee_colony",
            name="Colonia de Abejas Melíferas",
            trophic_level=TrophicLevel.PRIMARY_CONSUMER,
            base_population=50,  # Población inicial
            max_population=self.hive_capacity,
            reproduction_rate=0.12,
            mortality_rate=0.06,
            mobility=0.6,
            special_ability="Polinización: Aumenta reproducción de plantas cercanas"
        )
        
        # Flora inicial (recursos)
        wildflowers = Species(
            id="wildflowers",
            name="Flores Silvestres",
            trophic_level=TrophicLevel.PRODUCER,
            base_population=200,
            max_population=1000,
            reproduction_rate=0.15,
            mortality_rate=0.08,
            special_ability="Fuente de néctar para abejas"
        )
        
        # Añadir especies iniciales
        self.ecosystem.add_species(bee_colony)
        self.ecosystem.add_species(wildflowers)
        
        # Desbloquear especies iniciales adicionales
        self.unlock_species("herbs", self._create_species("herbs"))
        self.unlock_species("butterfly", self._create_species("butterfly"))
        
        # Mostrar mensaje de bienvenida
        print("🐝" * 30)
        print(f"\n🌻 BIENVENIDO A: {self.name} 🌻\n")
        print("Eres el espíritu guardián de un nuevo enjambre de abejas.")
        print("Tu misión: crear una colonia próspera que enriquezca el ecosistema.\n")
        print("RECUERDA:")
        print("  • La extinción de cualquier especie es un fracaso")
        print("  • El equilibrio vale más que el crecimiento desmedido")
        print("  • La polinización beneficia a TODAS las especies\n")
        print("🐝" * 30 + "\n")
    
    def unlock_species(self, species_id: str, species: Species):
        """Desbloquea una nueva especie para añadir al ecosistema"""
        if species_id not in self.unlocked_species:
            self.unlocked_species.append(species_id)
            print(f"\n🔓 ¡Nueva especie desbloqueada: {species.name}!")
            print(f"   {species.special_ability}\n")
    
    def add_species_to_ecosystem(self, species_id: str) -> bool:
        """Añade una especie desbloqueada al ecosistema"""
        if species_id not in self.unlocked_species:
            print(f"❌ Especie {species_id} aún no está desbloqueada")
            return False
        
        if species_id in self.ecosystem.species:
            print(f"⚠️  {species_id} ya está en el ecosistema")
            return False
        
        # Crear especies según ID
        species = self._create_species(species_id)
        if species:
            self.ecosystem.add_species(species)
            print(f"✅ {species.name} añadida al ecosistema con {species.base_population} individuos")
            return True
        return False
    
    def _create_species(self, species_id: str) -> Optional[Species]:
        """Factory para crear especies por ID"""
        species_templates = {
            "oak_tree": Species(
                id="oak_tree",
                name="Roble Joven",
                trophic_level=TrophicLevel.PRODUCER,
                base_population=20,
                max_population=200,
                reproduction_rate=0.05,
                mortality_rate=0.03,
                special_ability="Provee hábitat y estabiliza el suelo"
            ),
            "herbs": Species(
                id="herbs",
                name="Hierbas Aromáticas",
                trophic_level=TrophicLevel.PRODUCER,
                base_population=100,
                max_population=500,
                reproduction_rate=0.18,
                mortality_rate=0.1,
                special_ability="Atrae polinizadores variados"
            ),
            "butterfly": Species(
                id="butterfly",
                name="Mariposa Monarca",
                trophic_level=TrophicLevel.PRIMARY_CONSUMER,
                base_population=30,
                max_population=300,
                reproduction_rate=0.14,
                mortality_rate=0.09,
                mobility=0.8,
                special_ability="Polinización de larga distancia",
                mutualistic_ids=["wildflowers"]
            ),
            "ladybug": Species(
                id="ladybug",
                name="Mariquita",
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
                name="Pulgón",
                trophic_level=TrophicLevel.PRIMARY_CONSUMER,
                base_population=80,
                max_population=800,
                reproduction_rate=0.25,
                mortality_rate=0.12,
                special_ability="Indicador de desequilibrio (sobrepoblación)"
            ),
            "spider": Species(
                id="spider",
                name="Araña de Jardín",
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
                name="Colibrí",
                trophic_level=TrophicLevel.SECONDARY_CONSUMER,
                base_population=15,
                max_population=150,
                reproduction_rate=0.08,
                mortality_rate=0.05,
                mobility=0.95,
                prey_ids=["butterfly"],
                mutualistic_ids=["wildflowers", "herbs"],
                special_ability="Polinizador aéreo de alta eficiencia"
            ),
            "fungus": Species(
                id="fungus",
                name="Hongos Micorrízicos",
                trophic_level=TrophicLevel.DECOMPOSER,
                base_population=60,
                max_population=600,
                reproduction_rate=0.2,
                mortality_rate=0.1,
                mutualistic_ids=["oak_tree", "wildflowers"],
                special_ability="Mejora absorción de nutrientes en plantas"
            )
        }
        
        return species_templates.get(species_id)
    
    def expand_hive(self):
        """Expande la capacidad del panal"""
        upgrade_costs = {
            1: {"bees_needed": 100, "new_capacity": 750},
            2: {"bees_needed": 300, "new_capacity": 1000},
            3: {"bees_needed": 600, "new_capacity": 1500},
        }
        
        if self.hive_level in upgrade_costs:
            cost = upgrade_costs[self.hive_level]
            bee_pop = self.ecosystem.species.get("bee_colony", None)
            
            if bee_pop and bee_pop.base_population >= cost["bees_needed"]:
                self.hive_capacity = cost["new_capacity"]
                self.hive_level += 1
                bee_pop.max_population = self.hive_capacity
                print(f"\n🏠 ¡Panal expandido! Nivel {self.hive_level}")
                print(f"   Nueva capacidad: {self.hive_capacity} abejas")
                
                # Desbloquear nuevas especies al expandir
                if self.hive_level >= 2:
                    self.unlock_species("butterfly", self._create_species("butterfly"))
                if self.hive_level >= 3:
                    self.unlock_species("hummingbird", self._create_species("hummingbird"))
            else:
                print(f"\n❌ Necesitas {cost['bees_needed']} abejas para expandir")
                print(f"   Población actual: {bee_pop.base_population if bee_pop else 0}")
        else:
            print("\n✅ ¡Panal al máximo nivel!")
    
    def pollinate_action(self):
        """Acción de polinización manual"""
        if "bee_colony" not in self.ecosystem.species:
            print("❌ No tienes abejas")
            return
        
        bee_pop = self.ecosystem.species["bee_colony"].base_population
        
        # La polinización es más efectiva con más abejas
        pollination_gain = min(5.0, bee_pop / 50)
        self.pollination_progress = min(100.0, self.pollination_progress + pollination_gain)
        
        # Beneficio para las plantas
        if "wildflowers" in self.ecosystem.species:
            flowers = self.ecosystem.species["wildflowers"]
            bonus_growth = int(pollination_gain * 10)
            flowers.base_population = min(flowers.max_population, 
                                         flowers.base_population + bonus_growth)
        
        print(f"\n🌸 Polinización realizada: +{pollination_gain:.1f}% progreso")
        print(f"   Progreso total: {self.pollination_progress:.1f}%")
    
    def check_objectives(self):
        """Verifica el progreso de los objetivos"""
        metrics = self.ecosystem.calculate_biodiversity_metrics()
        balance = self.ecosystem.check_ecological_balance()
        
        # Objetivo 1: Primeros Pasos (100 abejas)
        if "bee_colony" in self.ecosystem.species:
            bee_pop = self.ecosystem.species["bee_colony"].base_population
            obj = self.objectives[0]
            obj.completion_value = bee_pop
            obj.is_completed = bee_pop >= obj.target_value
        
        # Objetivo 2: Crecimiento Sostenible (500 abejas)
        if "bee_colony" in self.ecosystem.species:
            bee_pop = self.ecosystem.species["bee_colony"].base_population
            obj = self.objectives[1]
            obj.completion_value = bee_pop
            obj.is_completed = bee_pop >= obj.target_value
        
        # Objetivo 3: Polinización (30%)
        obj = self.objectives[2]
        obj.completion_value = self.pollination_progress
        obj.is_completed = self.pollination_progress >= obj.target_value
        
        # Objetivo 4: Índice de Margalef > 1.5
        obj = self.objectives[3]
        obj.completion_value = metrics['margalef']
        obj.is_completed = metrics['margalef'] >= obj.target_value
        
        # Objetivo 5: 8+ especies
        obj = self.objectives[4]
        obj.completion_value = metrics['species_richness']
        obj.is_completed = metrics['species_richness'] >= obj.target_value
        
        # Objetivo 6: Sin extinciones
        obj = self.objectives[5]
        obj.completion_value = 1.0 if len(self.ecosystem.extinctions) == 0 else 0.0
        obj.is_completed = len(self.ecosystem.extinctions) == 0
    
    def update_phase(self):
        """Actualiza la fase del escenario basada en el progreso"""
        completed_count = sum(1 for obj in self.objectives if obj.is_completed)
        
        if completed_count < 2:
            self.phase = ScenarioPhase.EXPANSION
        elif completed_count < 4:
            self.phase = ScenarioPhase.POLLINATION
        elif completed_count < 6:
            self.phase = ScenarioPhase.BALANCE
        else:
            self.phase = ScenarioPhase.ENDGAME
    
    def show_tutorial(self, topic: str):
        """Muestra mensajes de tutorial"""
        if topic in self.tutorials_shown:
            return
        
        tutorials = {
            "extinction_warning": """
⚠️  TUTORIAL: EXTINCIONES ⚠️
Una especie se ha extinguido en tu ecosistema.

CONSECUENCIAS:
• -50% de penalización en puntuación final
• Posible colapso de cadena trófica
• Dificultad para recuperar el equilibrio

PREVENCIÓN:
• Monitorea poblaciones pequeñas
• Añade depredadores para controlar sobrepoblación
• Mantén diversidad de especies
""",
            "overpopulation": """
📊 TUTORIAL: SOBREPOBLACIÓN 📊
Una especie representa más del 40% del ecosistema.

PROBLEMAS:
• Reduce el índice de equitatividad
• Riesgo de agotar recursos
• Vulnerable a enfermedades

SOLUCIONES:
• Introduce depredadores naturales
• Expande el hábitat disponible
• Fomenta otras especies
""",
            "mutualism": """
🤝 TUTORIAL: MUTUALISMO 🤝
Algunas especies tienen relaciones beneficiosas.

EJEMPLOS:
• Abejas ↔ Flores (polinización)
• Hongos ↔ Árboles (nutrientes)
• Colibríes ↔ Plantas (néctar/polínización)

BENEFICIOS:
• Mayor tasa de reproducción
• Resistencia a enfermedades
• Bonus de puntuación
""",
            "janzen_connell": """
🌳 TUTORIAL: HIPÓTESIS DE JANZEN-CONNELL 🌳
Los árboles cerca de padres de la misma especie
tienen mayor mortalidad por patógenos específicos.

ESTRATEGIA:
• Dispersa las especies vegetalas
• No concentres todas las plantas juntas
• Usa animales dispersores de semillas

RECOMPENSA:
• Mayor biodiversidad
• Ecosistema más resiliente
"""
        }
        
        if topic in tutorials:
            print(tutorials[topic])
            self.tutorials_shown.add(topic)
    
    def simulate_tick(self):
        """Simula un tick de tiempo"""
        self.ticks += 1
        
        # Simular ecosistema
        self.ecosystem.simulate_tick(dt=1.0)
        
        # Verificar objetivos
        self.check_objectives()
        
        # Actualizar fase
        self.update_phase()
        
        # Mostrar alertas de tutorial
        balance = self.ecosystem.check_ecological_balance()
        
        for warning in balance['warnings']:
            if warning['type'] == 'EXTINCTION' and "extinction_warning" not in self.tutorials_shown:
                self.show_tutorial("extinction_warning")
            elif warning['type'] == 'OVERPOPULATION' and "overpopulation" not in self.tutorials_shown:
                self.show_tutorial("overpopulation")
        
        # Progresión automática de polinización (pequeño bonus por tick)
        if "bee_colony" in self.ecosystem.species:
            bee_pop = self.ecosystem.species["bee_colony"].base_population
            auto_pollination = bee_pop / 500  # Más abejas = más polinización pasiva
            self.pollination_progress = min(100.0, self.pollination_progress + auto_pollination)
    
    def get_scenario_status(self) -> str:
        """Genera reporte del estado del escenario"""
        report = []
        report.append("\n" + "=" * 60)
        report.append(f"ESCENARIO: {self.name}")
        report.append("=" * 60)
        report.append(f"Fase: {self.phase.name}")
        report.append(f"Tick: {self.ticks}/{self.max_ticks}")
        report.append(f"Nivel del Panal: {self.hive_level} (Capacidad: {self.hive_capacity})")
        report.append(f"Progreso de Polinización: {self.pollination_progress:.1f}%")
        report.append("")
        
        report.append("🎯 OBJETIVOS:")
        for i, obj in enumerate(self.objectives, 1):
            icon = "✅" if obj.is_completed else "⬜"
            progress_bar = self._create_progress_bar(obj.completion_value, obj.target_value)
            report.append(f"  {icon} {i}. {obj.name}")
            report.append(f"      {obj.description}")
            report.append(f"      Progreso: {progress_bar} ({obj.completion_value:.1f}/{obj.target_value:.1f})")
        
        report.append("")
        report.append("🦋 ESPECIES DESBLOQUEADAS:")
        for sp_id in self.unlocked_species:
            in_ecosystem = "✅" if sp_id in self.ecosystem.species else "➕"
            report.append(f"  {in_ecosystem} {sp_id}")
        
        report.append("")
        report.append(self.ecosystem.generate_report())
        
        return "\n".join(report)
    
    def _create_progress_bar(self, current: float, target: float, length: int = 20) -> str:
        """Crea una barra de progreso visual"""
        if target == 0:
            return "[" + " " * length + "]"
        
        ratio = min(1.0, current / target)
        filled = int(length * ratio)
        bar = "█" * filled + "-" * (length - filled)
        return f"[{bar}]"
    
    def is_game_over(self) -> bool:
        """Verifica si el juego ha terminado"""
        return self.ticks >= self.max_ticks or self.phase == ScenarioPhase.ENDGAME
    
    def calculate_final_score(self) -> dict:
        """Calcula la puntuación final del escenario"""
        base_score = self.ecosystem.get_score()
        
        # Bonus por objetivos completados
        completed_objectives = sum(1 for obj in self.objectives if obj.is_completed)
        objective_bonus = completed_objectives * 50
        
        # Bonus por polinización
        pollination_bonus = self.pollination_progress * 2
        
        # Multiplicador por fase alcanzada
        phase_multipliers = {
            ScenarioPhase.SETUP: 0.5,
            ScenarioPhase.EXPANSION: 0.75,
            ScenarioPhase.POLLINATION: 1.0,
            ScenarioPhase.BALANCE: 1.25,
            ScenarioPhase.ENDGAME: 1.5
        }
        phase_multiplier = phase_multipliers.get(self.phase, 1.0)
        
        final_score = (base_score + objective_bonus + pollination_bonus) * phase_multiplier
        
        # Penalización definitiva por extinciones
        extinction_count = len(self.ecosystem.extinctions)
        if extinction_count > 0:
            final_score *= (0.5 ** extinction_count)  # -50% por cada extinción
        
        return {
            'base_score': base_score,
            'objective_bonus': objective_bonus,
            'pollination_bonus': pollination_bonus,
            'phase_multiplier': phase_multiplier,
            'extinction_penalty': extinction_count,
            'final_score': final_score,
            'objectives_completed': completed_objectives,
            'total_objectives': len(self.objectives)
        }
    
    def show_end_screen(self):
        """Muestra la pantalla final del escenario"""
        results = self.calculate_final_score()
        
        print("\n" + "🏆" * 30)
        print(f"\n{'FIN DEL ESCENARIO':^60}")
        print(f"\n{self.name} - Resultados\n")
        
        print("📊 PUNTUACIÓN:")
        print(f"   Puntuación base:        {results['base_score']:.2f}")
        print(f"   Bonus por objetivos:    +{results['objective_bonus']:.2f} ({results['objectives_completed']}/{results['total_objectives']})")
        print(f"   Bonus por polinización: +{results['pollination_bonus']:.2f}")
        print(f"   Multiplicador de fase:  x{results['phase_multiplier']}")
        
        if results['extinction_penalty'] > 0:
            print(f"\n   ⚠️  PENALIZACIÓN POR EXTINCIONES: {results['extinction_penalty']} especie(s)")
            print(f"      Multiplicador: {0.5 ** results['extinction_penalty']:.2f}")
        
        print(f"\n   {'='*40}")
        print(f"   PUNTUACIÓN FINAL: {results['final_score']:.2f}")
        print(f"   {'='*40}\n")
        
        # Evaluación cualitativa
        if results['extinction_penalty'] > 0:
            print("💀 EVALUACIÓN: ECOSISTEMA FALLIDO")
            print("   Las extinciones son irreversibles. Intenta de nuevo manteniendo todas las especies.")
        elif results['final_score'] >= 1000:
            print("🌟 EVALUACIÓN: MAESTRO DE LA BIODIVERSIDAD")
            print("   ¡Excepcional! Has creado un ecosistema perfectamente equilibrado.")
        elif results['final_score'] >= 700:
            print("🌿 EVALUACIÓN: GUARDIÁN EXPERIMENTADO")
            print("   Muy bien. Tu ecosistema es diverso y saludable.")
        elif results['final_score'] >= 400:
            print("🌱 EVALUACIÓN: APRENDIZ PROMETEDOR")
            print("   Buen comienzo. Sigue practicando para mejorar el equilibrio.")
        else:
            print("🍃 EVALUACIÓN: PRINCIPIANTE")
            print("   Necesitas trabajar en la gestión del ecosistema. ¡Inténtalo de nuevo!")
        
        print("\n" + "🏆" * 30 + "\n")


# Función para jugar el escenario
def play_scenario():
    """Función principal para jugar el escenario tutorial"""
    scenario = BeeHiveScenario()
    
    # Mostrar estado inicial
    print(scenario.get_scenario_status())
    
    # Bucle principal del juego
    while not scenario.is_game_over():
        print("\n" + "-" * 60)
        print(f"TICK {scenario.ticks + 1}/{scenario.max_ticks}")
        print("-" * 60)
        
        # Mostrar opciones
        print("\nACCIONES DISPONIBLES:")
        print("  1. Simular tick (avanzar tiempo)")
        print("  2. Expandir panal")
        print("  3. Polinizar manualmente")
        print("  4. Añadir especie al ecosistema")
        print("  5. Ver estado completo")
        print("  6. Ver especies desbloqueadas")
        
        choice = input("\nElige una acción (1-6): ").strip()
        
        if choice == "1":
            scenario.simulate_tick()
            print("✅ Tick simulado")
        
        elif choice == "2":
            scenario.expand_hive()
        
        elif choice == "3":
            scenario.pollinate_action()
        
        elif choice == "4":
            print("\nEspecies disponibles para añadir:")
            for sp_id in scenario.unlocked_species:
                if sp_id not in scenario.ecosystem.species:
                    print(f"  • {sp_id}")
            
            if scenario.unlocked_species:
                sp_choice = input("ID de la especie a añadir: ").strip()
                scenario.add_species_to_ecosystem(sp_choice)
        
        elif choice == "5":
            print(scenario.get_scenario_status())
        
        elif choice == "6":
            print("\nEspecies desbloqueadas:")
            for sp_id in scenario.unlocked_species:
                status = "en ecosistema" if sp_id in scenario.ecosystem.species else "disponible"
                print(f"  • {sp_id} ({status})")
        
        else:
            print("❌ Opción no válida")
        
        # Auto-guardar cada 10 ticks
        if scenario.ticks % 10 == 0 and scenario.ticks > 0:
            print(f"\n💾 Punto de control alcanzado (tick {scenario.ticks})")
    
    # Fin del juego
    scenario.show_end_screen()


def main():
    """Función principal para Streamlit"""
    import streamlit as st

    st.set_page_config(page_title="Biodiversity Equilibrium", page_icon="🐝", layout="wide")
    st.title("🐝 Biodiversity Equilibrium — El Panal Dorado")

    # Inicializar escenario en session_state
    if "scenario" not in st.session_state:
        import io, contextlib
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            st.session_state.scenario = BeeHiveScenario()
        st.session_state.log = buf.getvalue()

    scenario: BeeHiveScenario = st.session_state.scenario

    # ── Sidebar: estado ──────────────────────────────────────────────
    with st.sidebar:
        st.header("Estado del escenario")
        st.metric("Tick", f"{scenario.ticks} / {scenario.max_ticks}")
        st.metric("Fase", scenario.phase.name)
        st.metric("Polinización", f"{scenario.pollination_progress:.1f}%")
        st.metric("Nivel del Panal", scenario.hive_level)

        st.subheader("Objetivos")
        for obj in scenario.objectives:
            icon = "✅" if obj.is_completed else "🔲"
            st.write(f"{icon} **{obj.name}**: {obj.completion_value:.1f}/{obj.target_value:.1f}")

    # ── Panel principal ───────────────────────────────────────────────
    if scenario.is_game_over():
        results = scenario.calculate_final_score()
        st.success(f"🏆 Fin del escenario — Puntuación final: **{results['final_score']:.2f}**")
        st.json(results)
        if st.button("🔄 Jugar de nuevo"):
            del st.session_state["scenario"]
            del st.session_state["log"]
            st.rerun()
        return

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Acciones")
        if st.button("⏩ Simular tick"):
            import io, contextlib
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                scenario.simulate_tick()
            st.session_state.log = buf.getvalue()
            st.rerun()

        if st.button("🏗 Expandir panal"):
            import io, contextlib
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                scenario.expand_hive()
            st.session_state.log = buf.getvalue()
            st.rerun()

        if st.button("🌸 Polinizar manualmente"):
            import io, contextlib
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                scenario.pollinate_action()
            st.session_state.log = buf.getvalue()
            st.rerun()

        st.subheader("Añadir especie al ecosistema")
        available = [
            sp_id for sp_id in scenario.unlocked_species
            if sp_id not in scenario.ecosystem.species
        ]
        if available:
            chosen = st.selectbox("Especie disponible", available)
            if st.button("➕ Añadir especie"):
                import io, contextlib
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    scenario.add_species_to_ecosystem(chosen)
                st.session_state.log = buf.getvalue()
                st.rerun()
        else:
            st.info("Todas las especies desbloqueadas ya están en el ecosistema.")

    with col2:
        st.subheader("Ecosistema")
        metrics = scenario.ecosystem.calculate_biodiversity_metrics()
        c1, c2, c3 = st.columns(3)
        c1.metric("Riqueza de especies", metrics.get("species_richness", 0))
        c2.metric("Margalef", f"{metrics.get('margalef', 0):.3f}")
        c3.metric("Puntuación eco", f"{scenario.ecosystem.get_score():.2f}")

        st.subheader("Poblaciones")
        pop_data = {
            sp.name: sp.base_population
            for sp in scenario.ecosystem.species.values()
        }
        if pop_data:
            import pandas as pd
            df = pd.DataFrame(list(pop_data.items()), columns=["Especie", "Población"])
            st.bar_chart(df.set_index("Especie"))

    # ── Log de salida ─────────────────────────────────────────────────
    if st.session_state.get("log"):
        with st.expander("📋 Registro de actividad"):
            st.text(st.session_state.log)


if __name__ == "__main__":
    print("\n🐝 BIODIVERSITY EQUILIBRIUM 🐝")
    print("Escenario Tutorial: El Panal Dorado\n")
    
    # Preguntar si quiere jugar o solo ver demo
    mode = input("¿Modo automático (demo) o manual? (a/m): ").strip().lower()
    
    if mode == "a":
        # Modo automático/demo
        scenario = BeeHiveScenario()
        
        print("\n🎬 INICIANDO DEMOSTRACIÓN AUTOMÁTICA...\n")
        
        # Añadir algunas especies automáticamente
        scenario.add_species_to_ecosystem("herbs")
        scenario.add_species_to_ecosystem("butterfly")
        
        # Simular ticks
        for i in range(50):
            scenario.simulate_tick()
            
            if scenario.ticks % 10 == 0:
                print(f"\n--- Tick {scenario.ticks} ---")
                metrics = scenario.ecosystem.calculate_biodiversity_metrics()
                print(f"Biodiversidad (Margalef): {metrics['margalef']:.3f}")
                print(f"Especies: {metrics['species_richness']}")
                print(f"Puntuación: {scenario.ecosystem.get_score():.2f}")
        
        scenario.show_end_screen()
    
    else:
        # Modo manual interactivo
        play_scenario()
