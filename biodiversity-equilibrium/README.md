# Biodiversity Equilibrium

🌿 **Un juego de estrategia en tiempo real donde el objetivo es crear equilibrio ecológico, no destruir.**

## Concepto

A diferencia de los RTS tradicionales (Warcraft, Command & Conquer), en **Biodiversity Equilibrium** ganas creando un ecosistema diverso y equilibrado. La extinción de una especie es la peor acción posible.

## Características Principales

### 🎯 Sistema de Victoria Único
- **Índice de Margalef**: Mide la riqueza de especies
- **Índice de Shannon**: Considera abundancia relativa
- **Índice de Simpson**: Probabilidad de diversidad
- **Equitatividad**: Distribución uniforme entre especies

### ⚠️ Penalizaciones
- **Extinción de especie**: -50% de puntuación por cada especie perdida
- **Sobrepoblación**: Reducción gradual si una especie >40% del total
- **Colapso trófico**: Penalización por cadenas alimentarias rotas

### 🧠 Teorías Ecológicas Implementadas
1. **Hipótesis de Janzen-Connell**: Los árboles cerca de padres de la misma especie tienen mayor mortalidad
2. **Dispersión de semillas**: Primates y aves crean corredores de biodiversidad
3. **Control biológico**: Depredadores especializados controlan plagas sin eliminarlas

## Estructura del Proyecto

```
biodiversity-equilibrium/
├── docs/                      # Documentación
│   └── GAME_DESIGN.md         # Diseño completo del juego
├── src/
│   └── core/
│       └── ecosystem_engine.py # Motor de simulación
├── scenarios/
│   └── bee_hive_scenario.py    # Escenario tutorial
├── assets/                     # Recursos gráficos (futuro)
└── scenarios/                  # Más escenarios (futuro)
```

## Instalación y Ejecución

### Requisitos
- Python 3.8+
- No requiere dependencias externas (usa solo librerías estándar)

### Ejecutar el Motor de Simulación

```bash
cd biodiversity-equilibrium
python src/core/ecosystem_engine.py
```

### Jugar el Escenario Tutorial

```bash
cd biodiversity-equilibrium
PYTHONPATH=. python scenarios/bee_hive_scenario.py
```

El escenario ofrece dos modos:
- **Automático (demo)**: Ve una simulación automática
- **Manual**: Juega interactivamente tomando decisiones

## Escenarios Disponibles

### 1. El Panal Dorado (Tutorial) 🐝
- **Especie principal**: Abejas melíferas
- **Objetivos**:
  - Establecer colonia (100+ abejas)
  - Crecimiento sostenible (500+ abejas)
  - Polinización (30% de flora)
  - Índice de Margalef > 1.5
  - 8+ especies en el ecosistema
  - Cero extinciones

### Próximos Escenarios (En Desarrollo)
- **La Selva Dispersa**: Primates dispersando semillas
- **Equilibrio Acuático**: Libélulas controlando insectos
- **El Bosque Templado**: Red trófica completa con 15+ especies

## Especies y Roles Ecológicos

### Productores
- 🌳 Robles: Proveen hábitat
- 🌸 Flores Silvestres: Fuente de néctar
- 🌿 Hierbas Aromáticas: Atraen polinizadores

### Consumidores Primarios
- 🐝 Abejas: Polinización
- 🦋 Mariposas: Polinización de larga distancia
- 🐛 Orugas: Control de vegetación

### Consumidores Secundarios
- 🪰 Libélulas: Control de insectos voladores
- 🐞 Mariquitas: Control biológico de plagas
- 🕷️ Arañas: Red trófica secundaria

### Descomponedores
- 🍄 Hongos: Reciclaje de nutrientes

## Mecánicas de Juego

### Fases del Juego
1. **Establecimiento**: Elegir ubicación, recursos iniciales
2. **Expansión**: Crecimiento poblacional, diversificación
3. **Equilibrio**: Mantenimiento, gestión de relaciones
4. **Madurez**: Ecosistema autosostenible, scoring final

### Acciones del Jugador
- Añadir especies al ecosistema
- Expandir infraestructura (panales, nidos)
- Polinización manual (bonus)
- Monitorear índices de biodiversidad
- Responder a alertas de desequilibrio

## Sistema de Puntuación

```
Puntuación Base = (Margalef × 100) + (Shannon × 50) + 
                  (Simpson × 50) + (Equitatividad × 100) +
                  (Riqueza × 25)

Bonus = Objetivos completados + Polinización

Multiplicador = Fase alcanzada × Penalizaciones

FINAL = (Base + Bonus) × Multiplicador
```

### Evaluación Final
- 🌟 **Maestro de la Biodiversidad**: 1000+ puntos
- 🌿 **Guardián Experimentado**: 700-999 puntos
- 🌱 **Aprendiz Prometedor**: 400-699 puntos
- 🍃 **Principiante**: <400 puntos
- 💀 **Ecosistema Fallido**: Cualquier extinción

## Filosofía de Diseño

> *"La naturaleza no compite, coopera. El ganador es aquel que mejor se integra."*

Este juego busca:
- ✅ Enseñar ecología de forma divertida
- ✅ Cambiar el paradigma de "destruir para ganar"
- ✅ Mostrar la importancia de cada especie
- ✅ Crear satisfacción mediante el equilibrio, no la dominación

## Roadmap

### Fase 1: Prototipo (Actual) ✅
- [x] Motor de simulación básico
- [x] Cálculo de índices de biodiversidad
- [x] Sistema de relaciones tróficas
- [x] Escenario tutorial funcional

### Fase 2: Expansión
- [ ] Interfaz gráfica (Godot/Unity)
- [ ] Más escenarios y especies
- [ ] Sistema de logros
- [ ] Tutoriales interactivos

### Fase 3: Pulido
- [ ] Assets gráficos definitivos
- [ ] Banda sonora ambiental
- [ ] Balance de mecánicas
- [ ] Testing exhaustivo

### Fase 4: Lanzamiento
- [ ] Versión beta pública
- [ ] Feedback de comunidad
- [ ] Localización multi-idioma
- [ ] Publicación en plataformas

## Contribuciones

¡Las contribuciones son bienvenidas! Áreas de interés:
- Biólogos/ecólogos para precisión científica
- Diseñadores de juegos para balance
- Artistas para assets naturales
- Programadores para IA y optimización

## Licencia

Este proyecto es educativo y de código abierto. 

---

**Desarrollado con 🌍 para crear conciencia sobre la importancia de la biodiversidad**

*"En la naturaleza, nada existe en aislamiento. Cada especie es un hilo en el tapiz de la vida."*
