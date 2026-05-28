"""
Biodiversity Equilibrium - Test Suite

Pruebas unitarias para verificar el funcionamiento del motor de ecosistema.
"""

import unittest
from src.core.ecosystem_engine import (
    Species, Ecosystem, TrophicLevel, BiodiversityCalculator
)


class TestBiodiversityCalculators(unittest.TestCase):
    """Tests para las calculadoras de índices de biodiversidad"""
    
    def test_margalef_index_basic(self):
        """Test básico del índice de Margalef"""
        counts = {"sp1": 10, "sp2": 20, "sp3": 30}
        result = BiodiversityCalculator.margalef_index(counts)
        self.assertGreater(result, 0)
        self.assertLess(result, 10)
    
    def test_margalef_index_empty(self):
        """Margalef con diccionario vacío debe retornar 0"""
        result = BiodiversityCalculator.margalef_index({})
        self.assertEqual(result, 0.0)
    
    def test_margalef_index_single_species(self):
        """Margalef con una sola especie debe retornar 0"""
        result = BiodiversityCalculator.margalef_index({"sp1": 100})
        self.assertEqual(result, 0.0)
    
    def test_shannon_index_basic(self):
        """Test básico del índice de Shannon"""
        counts = {"sp1": 25, "sp2": 25, "sp3": 25, "sp4": 25}
        result = BiodiversityCalculator.shannon_index(counts)
        # Distribución uniforme debería dar alto índice
        self.assertGreater(result, 1.0)
    
    def test_shannon_index_empty(self):
        """Shannon con diccionario vacío debe retornar 0"""
        result = BiodiversityCalculator.shannon_index({})
        self.assertEqual(result, 0.0)
    
    def test_simpson_index_basic(self):
        """Test básico del índice de Simpson"""
        counts = {"sp1": 10, "sp2": 20, "sp3": 30}
        result = BiodiversityCalculator.simpson_index(counts)
        self.assertGreaterEqual(result, 0)
        self.assertLessEqual(result, 1)
    
    def test_evenness_uniform(self):
        """Equitatividad debería ser 1.0 con distribución perfecta"""
        counts = {"sp1": 25, "sp2": 25, "sp3": 25, "sp4": 25}
        result = BiodiversityCalculator.evenness(counts)
        self.assertAlmostEqual(result, 1.0, places=2)
    
    def test_evenness_uneven(self):
        """Equitatividad debería ser baja con distribución desigual"""
        counts = {"sp1": 97, "sp2": 1, "sp3": 1, "sp4": 1}
        result = BiodiversityCalculator.evenness(counts)
        self.assertLess(result, 0.6)


class TestSpecies(unittest.TestCase):
    """Tests para la clase Species"""
    
    def setUp(self):
        """Configurar especies de prueba"""
        self.bee = Species(
            id="bee_001",
            name="Abeja Melífera",
            trophic_level=TrophicLevel.PRIMARY_CONSUMER,
            base_population=100,
            max_population=1000,
            reproduction_rate=0.1,
            mortality_rate=0.05
        )
    
    def test_is_endangered(self):
        """Verificar detección de especie en peligro"""
        self.assertFalse(self.bee.is_endangered())
        
        self.bee.base_population = 50  # 5% del máximo
        self.assertTrue(self.bee.is_endangered())
    
    def test_is_extinct(self):
        """Verificar detección de extinción"""
        self.assertFalse(self.bee.is_extinct())
        
        self.bee.base_population = 0
        self.assertTrue(self.bee.is_extinct())
    
    def test_ecological_role(self):
        """Verificar descripción de rol ecológico"""
        role = self.bee.ecological_role()
        self.assertIn("Consumidor", role)


class TestEcosystem(unittest.TestCase):
    """Tests para la clase Ecosystem"""
    
    def setUp(self):
        """Configurar ecosistema de prueba"""
        self.ecosystem = Ecosystem("Test Ecosystem")
        
        # Añadir especies básicas
        producer = Species(
            id="plant_001",
            name="Planta Test",
            trophic_level=TrophicLevel.PRODUCER,
            base_population=100,
            max_population=500
        )
        
        consumer = Species(
            id="herbivore_001",
            name="Herbívoro Test",
            trophic_level=TrophicLevel.PRIMARY_CONSUMER,
            base_population=50,
            max_population=200
        )
        
        self.ecosystem.add_species(producer)
        self.ecosystem.add_species(consumer)
    
    def test_add_species(self):
        """Verificar que se pueden añadir especies"""
        self.assertEqual(len(self.ecosystem.species), 2)
    
    def test_get_species_counts(self):
        """Verificar conteo de especies"""
        counts = self.ecosystem.get_species_counts()
        self.assertIn("plant_001", counts)
        self.assertIn("herbivore_001", counts)
        self.assertEqual(counts["plant_001"], 100)
    
    def test_update_population(self):
        """Verificar actualización de población"""
        self.ecosystem.update_population("plant_001", 150)
        self.assertEqual(self.ecosystem.species["plant_001"].base_population, 150)
    
    def test_update_population_bounds(self):
        """Verificar que la población respeta límites"""
        self.ecosystem.update_population("plant_001", 1000)  # > max
        self.assertEqual(self.ecosystem.species["plant_001"].base_population, 500)
        
        self.ecosystem.update_population("plant_001", -50)  # < 0
        self.assertEqual(self.ecosystem.species["plant_001"].base_population, 0)
    
    def test_calculate_biodiversity_metrics(self):
        """Verificar cálculo de métricas de biodiversidad"""
        metrics = self.ecosystem.calculate_biodiversity_metrics()
        
        self.assertIn("margalef", metrics)
        self.assertIn("shannon", metrics)
        self.assertIn("simpson", metrics)
        self.assertEqual(metrics["species_richness"], 2)
        self.assertEqual(metrics["total_individuals"], 150)
    
    def test_check_ecological_balance_balanced(self):
        """Verificar detección de equilibrio"""
        balance = self.ecosystem.check_ecological_balance()
        self.assertIn("status", balance)
        self.assertIn("warnings", balance)
    
    def test_simulate_tick(self):
        """Verificar simulación de tick"""
        initial_pop = self.ecosystem.species["plant_001"].base_population
        self.ecosystem.simulate_tick(dt=1.0)
        final_pop = self.ecosystem.species["plant_001"].base_population
        
        # La población debería cambiar (crecer o decrecer)
        self.assertIsInstance(final_pop, int)
        self.assertGreaterEqual(final_pop, 0)
    
    def test_get_score(self):
        """Verificar cálculo de puntuación"""
        score = self.ecosystem.get_score()
        self.assertGreater(score, 0)
    
    def test_extinction_detection(self):
        """Verificar detección de extinciones"""
        self.ecosystem.update_population("herbivore_001", 0)
        
        # Verificar que la especie está en la lista de extintas
        self.assertIn("herbivore_001", self.ecosystem.extinctions)
        
        # Verificar que el balance reporta extinción
        balance = self.ecosystem.check_ecological_balance()
        self.assertEqual(balance['extinctions_count'], 1)


class TestScenarioIntegration(unittest.TestCase):
    """Tests de integración para escenarios"""
    
    def test_ecosystem_growth(self):
        """Verificar crecimiento del ecosistema en múltiples ticks"""
        ecosystem = Ecosystem("Growth Test")
        
        species = Species(
            id="fast_grower",
            name="Crecimiento Rápido",
            trophic_level=TrophicLevel.PRODUCER,
            base_population=50,
            max_population=1000,
            reproduction_rate=0.2,
            mortality_rate=0.05
        )
        
        ecosystem.add_species(species)
        initial_total = ecosystem.get_species_counts()["fast_grower"]
        
        # Simular 20 ticks
        for _ in range(20):
            ecosystem.simulate_tick(dt=1.0)
        
        final_total = ecosystem.get_species_counts()["fast_grower"]
        
        # Debería haber crecido (pero no exceder el máximo)
        self.assertGreater(final_total, initial_total)
        self.assertLessEqual(final_total, species.max_population)
    
    def test_food_web_dynamics(self):
        """Verificar dinámica básica de red trófica"""
        ecosystem = Ecosystem("Food Web Test")
        
        # Crear cadena trófica simple
        plant = Species(
            id="plant",
            name="Planta",
            trophic_level=TrophicLevel.PRODUCER,
            base_population=200,
            max_population=1000,
            reproduction_rate=0.15
        )
        
        herbivore = Species(
            id="herbivore",
            name="Herbívoro",
            trophic_level=TrophicLevel.PRIMARY_CONSUMER,
            base_population=50,
            max_population=300,
            reproduction_rate=0.1,
            prey_ids=["plant"]
        )
        
        predator = Species(
            id="predator",
            name="Depredador",
            trophic_level=TrophicLevel.SECONDARY_CONSUMER,
            base_population=20,
            max_population=100,
            reproduction_rate=0.08,
            prey_ids=["herbivore"]
        )
        
        # Establecer relaciones
        plant.predator_ids = ["herbivore"]
        herbivore.predator_ids = ["predator"]
        
        ecosystem.add_species(plant)
        ecosystem.add_species(herbivore)
        ecosystem.add_species(predator)
        
        # Simular
        for _ in range(30):
            ecosystem.simulate_tick(dt=1.0)
        
        # Verificar que ninguna especie se ha extinguido (en un sistema equilibrado)
        metrics = ecosystem.calculate_biodiversity_metrics()
        self.assertEqual(metrics["species_richness"], 3)


if __name__ == "__main__":
    print("🧪 Ejecutando tests de Biodiversity Equilibrium...\n")
    
    # Ejecutar tests
    unittest.main(verbosity=2)
