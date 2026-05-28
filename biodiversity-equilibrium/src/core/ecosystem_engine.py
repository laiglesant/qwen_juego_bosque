"""
Biodiversity Equilibrium - Core Engine Prototype

Este módulo contiene las clases base para la simulación del ecosistema.
Implementa:
- Sistema de especies
- Cálculo del índice de biodiversidad (Margalef, Shannon)
- Dinámica poblacional básica
- Detección de extinciones y desequilibrios
"""

import math
from dataclasses import dataclass, field
from typing import Dict, List, Optional
from enum import Enum
from datetime import datetime


class TrophicLevel(Enum):
    """Niveles tróficos en el ecosistema"""
    PRODUCER = 1        # Plantas, algas
    PRIMARY_CONSUMER = 2   # Herbívoros
    SECONDARY_CONSUMER = 3 # Carnívoros pequeños
    TERTIARY_CONSUMER = 4  # Depredadores apex
    DECOMPOSER = 5      # Hongos, bacterias


@dataclass
class Species:
    """Representa una especie en el ecosistema"""
    id: str
    name: str
    trophic_level: TrophicLevel
    base_population: int = 0
    max_population: int = 1000
    reproduction_rate: float = 0.1  # Tasa base de reproducción
    mortality_rate: float = 0.05    # Tasa base de mortalidad
    mobility: float = 0.0           # Capacidad de dispersión (0-1)
    special_ability: str = ""       # Habilidad especial (polinización, dispersión, etc.)
    
    # Relaciones ecológicas
    prey_ids: List[str] = field(default_factory=list)  # De qué se alimenta
    predator_ids: List[str] = field(default_factory=list)  # Quiénes lo depredan
    mutualistic_ids: List[str] = field(default_factory=list)  # Relaciones mutualistas
    
    def current_population(self) -> int:
        return self.base_population
    
    def is_endangered(self) -> bool:
        """Verifica si la especie está en peligro (< 10% de su población máxima)"""
        return self.base_population < (self.max_population * 0.1)
    
    def is_extinct(self) -> bool:
        """Verifica si la especie se ha extinguido"""
        return self.base_population <= 0
    
    def ecological_role(self) -> str:
        """Descripción del rol ecológico"""
        roles = {
            TrophicLevel.PRODUCER: "Productor primario - Base de la cadena trófica",
            TrophicLevel.PRIMARY_CONSUMER: "Consumidor primario - Controla vegetación",
            TrophicLevel.SECONDARY_CONSUMER: "Consumidor secundario - Control biológico",
            TrophicLevel.TERTIARY_CONSUMER: "Depredador tope - Regula el ecosistema",
            TrophicLevel.DECOMPOSER: "Descomponedor - Recicla nutrientes"
        }
        return roles.get(self.trophic_level, "Rol desconocido")


@dataclass
class PopulationSnapshot:
    """Registro histórico de población para análisis"""
    timestamp: datetime
    species_id: str
    population: int
    

class BiodiversityCalculator:
    """Calcula índices de biodiversidad"""
    
    @staticmethod
    def margalef_index(species_counts: Dict[str, int]) -> float:
        """
        Índice de Margalef: Mide la riqueza específica
        D = (S - 1) / ln(N)
        
        Donde:
        - S = número de especies
        - N = número total de individuos
        """
        if not species_counts:
            return 0.0
        
        S = len(species_counts)  # Número de especies
        N = sum(species_counts.values())  # Total de individuos
        
        if N <= 1 or S <= 1:
            return 0.0
        
        return (S - 1) / math.log(N)
    
    @staticmethod
    def shannon_index(species_counts: Dict[str, int]) -> float:
        """
        Índice de Shannon-Wiener: Mide diversidad considerando abundancia relativa
        H' = -Σ(pi * ln(pi))
        
        Donde:
        - pi = proporción de la especie i respecto al total
        """
        if not species_counts:
            return 0.0
        
        N = sum(species_counts.values())
        if N == 0:
            return 0.0
        
        H = 0.0
        for count in species_counts.values():
            if count > 0:
                pi = count / N
                H -= pi * math.log(pi)
        
        return H
    
    @staticmethod
    def simpson_index(species_counts: Dict[str, int]) -> float:
        """
        Índice de Simpson (diversidad): Probabilidad de que dos individuos 
        seleccionados al azar sean de especies diferentes
        D = 1 - Σ(ni/N)²
        """
        if not species_counts:
            return 0.0
        
        N = sum(species_counts.values())
        if N == 0:
            return 0.0
        
        sum_squares = sum((count / N) ** 2 for count in species_counts.values())
        return 1 - sum_squares
    
    @staticmethod
    def evenness(species_counts: Dict[str, int]) -> float:
        """
        Equitatividad de Pielou: Qué tan uniformemente distribuidas están las especies
        J' = H' / ln(S)
        """
        if not species_counts:
            return 0.0
        
        S = len(species_counts)
        if S <= 1:
            return 1.0
        
        H = BiodiversityCalculator.shannon_index(species_counts)
        return H / math.log(S)


class Ecosystem:
    """Simulación completa del ecosistema"""
    
    def __init__(self, name: str = "Ecosistema"):
        self.name = name
        self.species: Dict[str, Species] = {}
        self.population_history: List[PopulationSnapshot] = []
        self.extinctions: List[str] = []  # IDs de especies extintas
        self.start_time = datetime.now()
        
        # Umbrales de equilibrio
        self.overpopulation_threshold = 0.4  # 40% del total
        self.endangerment_threshold = 0.1    # 10% del máximo
    
    def add_species(self, species: Species) -> None:
        """Añade una especie al ecosistema"""
        self.species[species.id] = species
        self._record_snapshot(species.id, species.base_population)
    
    def remove_species(self, species_id: str) -> None:
        """Elimina una especie (extinción)"""
        if species_id in self.species:
            self.extinctions.append(species_id)
            del self.species[species_id]
    
    def update_population(self, species_id: str, new_population: int) -> None:
        """Actualiza la población de una especie"""
        if species_id not in self.species:
            raise ValueError(f"Especie {species_id} no existe en el ecosistema")
        
        species = self.species[species_id]
        species.base_population = max(0, min(new_population, species.max_population))
        self._record_snapshot(species_id, species.base_population)
        
        # Verificar extinción
        if species.is_extinct() and species_id not in self.extinctions:
            self.extinctions.append(species_id)
            print(f"⚠️  ALERTA: La especie {species.name} se ha EXTINGUIDO!")
    
    def _record_snapshot(self, species_id: str, population: int) -> None:
        """Registra un punto en el historial de población"""
        snapshot = PopulationSnapshot(
            timestamp=datetime.now(),
            species_id=species_id,
            population=population
        )
        self.population_history.append(snapshot)
    
    def get_species_counts(self) -> Dict[str, int]:
        """Obtiene diccionario de conteos actuales por especie"""
        return {sp.id: sp.base_population for sp in self.species.values()}
    
    def calculate_biodiversity_metrics(self) -> Dict[str, float]:
        """Calcula todos los índices de biodiversidad"""
        counts = self.get_species_counts()
        
        return {
            'margalef': BiodiversityCalculator.margalef_index(counts),
            'shannon': BiodiversityCalculator.shannon_index(counts),
            'simpson': BiodiversityCalculator.simpson_index(counts),
            'evenness': BiodiversityCalculator.evenness(counts),
            'species_richness': len(counts),
            'total_individuals': sum(counts.values()) if counts else 0
        }
    
    def check_ecological_balance(self) -> Dict[str, any]:
        """Verifica el estado de equilibrio del ecosistema"""
        counts = self.get_species_counts()
        total = sum(counts.values()) if counts else 0
        
        warnings = []
        status = "BALANCED"
        
        # Verificar sobrepoblación
        for sp_id, count in counts.items():
            if total > 0 and (count / total) > self.overpopulation_threshold:
                species = self.species[sp_id]
                warnings.append({
                    'type': 'OVERPOPULATION',
                    'species': species.name,
                    'percentage': (count / total) * 100,
                    'message': f"{species.name} representa {(count/total)*100:.1f}% del ecosistema"
                })
                status = "UNBALANCED"
        
        # Verificar especies en peligro
        for sp_id, species in self.species.items():
            if species.is_endangered():
                warnings.append({
                    'type': 'ENDANGERED',
                    'species': species.name,
                    'population': species.base_population,
                    'message': f"{species.name} en PELIGRO: solo {species.base_population} individuos"
                })
                status = "CRITICAL" if status != "EXTINCTION" else status
        
        # Verificar extinciones recientes
        if self.extinctions:
            warnings.append({
                'type': 'EXTINCTION',
                'count': len(self.extinctions),
                'species': [self.species[sid].name for sid in self.extinctions if sid in self.species],
                'message': f"{len(self.extinctions)} especie(s) extinta(s) - PENALIZACIÓN MÁXIMA"
            })
            status = "EXTINCTION"
        
        # Verificar cadenas tróficas incompletas
        trophic_levels_present = set(sp.trophic_level for sp in self.species.values())
        if len(trophic_levels_present) < 3 and len(self.species) > 2:
            warnings.append({
                'type': 'INCOMPLETE_FOOD_WEB',
                'levels': len(trophic_levels_present),
                'message': "Red trófica incompleta - Faltan niveles tróficos"
            })
        
        return {
            'status': status,
            'warnings': warnings,
            'metrics': self.calculate_biodiversity_metrics(),
            'extinctions_count': len(self.extinctions)
        }
    
    def simulate_tick(self, dt: float = 1.0) -> None:
        """
        Simula un paso de tiempo en el ecosistema
        dt: delta de tiempo en unidades arbitrarias
        
        Implementa dinámica poblacional básica tipo Lotka-Volterra simplificada
        """
        for species_id, species in list(self.species.items()):
            current_pop = species.base_population
            
            if current_pop <= 0:
                continue
            
            # Crecimiento logístico básico
            carrying_capacity_factor = 1 - (current_pop / species.max_population)
            
            # Tasa neta de crecimiento
            net_growth = (species.reproduction_rate - species.mortality_rate) * current_pop
            
            # Factor de capacidad de carga
            growth_with_capacity = net_growth * carrying_capacity_factor
            
            # Modificadores por relaciones ecológicas
            
            # Penalización por depredadores
            predator_pressure = 0
            for pred_id in species.predator_ids:
                if pred_id in self.species:
                    predator_pop = self.species[pred_id].base_population
                    predator_pressure += predator_pop * 0.01
            
            # Beneficio por presas disponibles
            prey_bonus = 0
            if species.prey_ids:
                for prey_id in species.prey_ids:
                    if prey_id in self.species:
                        prey_pop = self.species[prey_id].base_population
                        prey_bonus += prey_pop * 0.005
            
            # Calcular nueva población
            new_population = current_pop + (growth_with_capacity * dt) - (predator_pressure * dt) + (prey_bonus * dt)
            
            # Aplicar límites
            new_population = max(0, min(new_population, species.max_population))
            
            self.update_population(species_id, int(new_population))
    
    def get_score(self) -> float:
        """
        Calcula la puntuación final del jugador
        Basado en biodiversidad, penalizaciones por extinción, y tiempo en equilibrio
        """
        metrics = self.calculate_biodiversity_metrics()
        balance = self.check_ecological_balance()
        
        # Puntuación base basada en índices
        base_score = (
            metrics['margalef'] * 100 +
            metrics['shannon'] * 50 +
            metrics['simpson'] * 50 +
            metrics['evenness'] * 100
        )
        
        # Bonificación por riqueza de especies
        base_score += metrics['species_richness'] * 25
        
        # Penalizaciones
        extinction_penalty = len(self.extinctions) * 0.5  # -50% por cada extinción
        overpopulation_penalty = len([w for w in balance['warnings'] if w['type'] == 'OVERPOPULATION']) * 0.1
        
        # Factor multiplicador
        multiplier = 1.0 - extinction_penalty - overpopulation_penalty
        multiplier = max(0.1, multiplier)  # Mínimo 10% de la puntuación
        
        final_score = base_score * multiplier
        
        return final_score
    
    def generate_report(self) -> str:
        """Genera un reporte detallado del estado del ecosistema"""
        metrics = self.calculate_biodiversity_metrics()
        balance = self.check_ecological_balance()
        
        report = []
        report.append("=" * 60)
        report.append(f"REPORTE DEL ECOSISTEMA: {self.name}")
        report.append("=" * 60)
        report.append("")
        report.append("📊 MÉTRICAS DE BIODIVERSIDAD:")
        report.append(f"   Índice de Margalef: {metrics['margalef']:.3f}")
        report.append(f"   Índice de Shannon:  {metrics['shannon']:.3f}")
        report.append(f"   Índice de Simpson:  {metrics['simpson']:.3f}")
        report.append(f"   Equitatividad:      {metrics['evenness']:.3f}")
        report.append(f"   Riqueza de especies: {metrics['species_richness']}")
        report.append(f"   Total de individuos: {metrics['total_individuals']}")
        report.append("")
        report.append("🦋 ESPECIES PRESENTES:")
        for sp_id, species in self.species.items():
            status_icon = "✅"
            if species.is_endangered():
                status_icon = "⚠️"
            report.append(f"   {status_icon} {species.name}: {species.base_population}/{species.max_population}")
            report.append(f"       Rol: {species.ecological_role()}")
        
        if self.extinctions:
            report.append("")
            report.append("💀 ESPECIES EXTINTAS:")
            for ext_id in self.extinctions:
                report.append(f"   ❌ {ext_id}")
        
        report.append("")
        report.append(f"⚖️  ESTADO DEL EQUILIBRIO: {balance['status']}")
        
        if balance['warnings']:
            report.append("")
            report.append("⚠️  ALERTAS:")
            for warning in balance['warnings']:
                report.append(f"   • {warning['message']}")
        
        report.append("")
        report.append(f"🏆 PUNTUACIÓN ACTUAL: {self.get_score():.2f}")
        report.append("=" * 60)
        
        return "\n".join(report)


# Ejemplo de uso y pruebas
if __name__ == "__main__":
    print("🌿 Biodiversity Equilibrium - Motor de Simulación\n")
    
    # Crear ecosistema
    ecosystem = Ecosystem("Bosque Templado Demo")
    
    # Añadir especies
    oak_tree = Species(
        id="oak_001",
        name="Roble Europeo",
        trophic_level=TrophicLevel.PRODUCER,
        base_population=50,
        max_population=500,
        reproduction_rate=0.08,
        mortality_rate=0.03,
        special_ability="Provee hábitat para 200+ especies"
    )
    
    bee = Species(
        id="bee_001",
        name="Abeja Melífera",
        trophic_level=TrophicLevel.PRIMARY_CONSUMER,
        base_population=200,
        max_population=2000,
        reproduction_rate=0.15,
        mortality_rate=0.08,
        mobility=0.7,
        special_ability="Polinización",
        mutualistic_ids=["oak_001"]
    )
    
    dragonfly = Species(
        id="dragonfly_001",
        name="Libélula Común",
        trophic_level=TrophicLevel.SECONDARY_CONSUMER,
        base_population=30,
        max_population=300,
        reproduction_rate=0.1,
        mortality_rate=0.06,
        mobility=0.9,
        special_ability="Control de insectos voladores",
        prey_ids=["bee_001"]
    )
    
    bird = Species(
        id="bird_001",
        name="Petirrojo",
        trophic_level=TrophicLevel.TERTIARY_CONSUMER,
        base_population=15,
        max_population=150,
        reproduction_rate=0.05,
        mortality_rate=0.04,
        mobility=0.8,
        prey_ids=["dragonfly_001", "bee_001"]
    )
    
    fungus = Species(
        id="fungus_001",
        name="Hongo Descomponedor",
        trophic_level=TrophicLevel.DECOMPOSER,
        base_population=100,
        max_population=1000,
        reproduction_rate=0.2,
        mortality_rate=0.1,
        special_ability="Reciclaje de nutrientes"
    )
    
    # Añadir todas las especies
    for sp in [oak_tree, bee, dragonfly, bird, fungus]:
        ecosystem.add_species(sp)
    
    print("Estado inicial:")
    print(ecosystem.generate_report())
    
    # Simular varios ticks
    print("\n\n🔄 Simulando 10 ciclos de tiempo...\n")
    for i in range(10):
        ecosystem.simulate_tick(dt=1.0)
    
    print("Estado después de 10 ciclos:")
    print(ecosystem.generate_report())
    
    # Mostrar métricas detalladas
    print("\n\n📈 ANÁLISIS DETALLADO:")
    metrics = ecosystem.calculate_biodiversity_metrics()
    print(f"El ecosistema tiene {metrics['species_richness']} especies con {metrics['total_individuals']} individuos totales")
    print(f"Índice de Margalef: {metrics['margalef']:.3f} (ideal: >2.0 para ecosistemas diversos)")
    print(f"Equitatividad: {metrics['evenness']:.3f} (1.0 = distribución perfecta)")
    
    balance = ecosystem.check_ecological_balance()
    print(f"\nEstado: {balance['status']}")
    if balance['warnings']:
        print("Recomendaciones:")
        for w in balance['warnings']:
            print(f"  • {w['message']}")
