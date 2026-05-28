# Biodiversity Equilibrium - Game Design Document

## Concepto General

**Biodiversity Equilibrium** es un juego de estrategia en tiempo real (RTS) que simula ecosistemas naturales. A diferencia de los RTS tradicionales donde el objetivo es destruir al oponente, aquí el objetivo es **crear y mantener un equilibrio ecológico** con alta biodiversidad.

## Filosofía del Juego

- **No hay destrucción**: Eliminar una especie completa es la peor acción posible (penalización máxima)
- **Equilibrio sobre dominación**: Ganar significa lograr un ecosistema diverso y equilibrado
- **Cada especie importa**: Cada organismo tiene un rol ecológico específico
- **Interconexión**: Las acciones en una parte del ecosistema afectan a todo el sistema

## Mecánicas Principales

### 1. Sistema de Victoria: Índice de Biodiversidad

El ganador se determina por el **Índice de Margalef** u otros índices de diversidad:

```
D = (S - 1) / ln(N)
```

Donde:
- S = número de especies diferentes
- N = número total de individuos
- ln = logaritmo natural

**Factores de puntuación:**
- Diversidad de especies (riqueza específica)
- Equitatividad (distribución uniforme entre especies)
- Estabilidad del ecosistema (tiempo manteniendo el equilibrio)
- Redes tróficas completas (cadenas alimentarias funcionales)

### 2. Penalizaciones

- **Extinción de especie**: -50% de puntuación final por cada especie extinguida
- **Sobrepoblación**: Reducción gradual de puntos si una especie domina >40% del ecosistema
- **Colapso de cadena trófica**: Penalización si desaparecen depredadores clave

### 3. Teorías Ecológicas Implementadas

#### Hipótesis de Janzen-Connell
- Los árboles cerca de padres de la misma especie tienen mayor mortalidad
- Los patógenos y herbívoros específicos mantienen la diversidad
- **Mecánica**: El jugador debe dispersar especies para evitar acumulación de enemigos naturales

#### Dispersión de Semillas por Primates
- Ciertas especies (primates, aves) dispersan semillas
- Crean "corredores de biodiversidad"
- **Mecánica**: Unidades móviles que plantan vegetación al moverse

#### Control Biológico (Libélulas)
- Depredadores especializados controlan plagas
- Previenen sobrepoblación de insectos
- **Mecánica**: Desplegar depredadores para equilibrar poblaciones sin eliminarlas

## Especies y Roles

### Productores (Base de la cadena)
- **Plantas nativas**: Proporcionan recursos básicos
- **Árboles**: Crean hábitat, estabilizan suelo
- **Flores**: Atraen polinizadores

### Consumidores Primarios
- **Abejas**: Polinización, producción de miel, crecimiento de colonia
- **Hormigas**: Dispersión de semillas, aireación de suelo
- **Orugas**: Control de vegetación, alimento para depredadores

### Consumidores Secundarios
- **Libélulas**: Control de insectos voladores
- **Aves insectívoras**: Control de plagas
- **Arañas**: Control de poblaciones de insectos

### Descomponedores
- **Hongos**: Reciclaje de nutrientes
- **Bacterias**: Fertilidad del suelo

### Especies Clave (Keystone Species)
- **Lombrices**: Mejoran calidad del suelo dramáticamente
- **Murciélagos**: Polinización nocturna + control de insectos

## Estructura de Juego

### Modos de Juego

#### Campaña (Escenarios Temáticos)
Cada escenario representa un ecosistema diferente:

1. **El Panal Dorado** (Tutorial)
   - Especie: Abejas
   - Objetivo: Establecer colonia, alcanzar 500 abejas
   - Aprender: Ciclo de recursos, expansión de nido

2. **La Selva Dispersa**
   - Especies: Primates + Árboles nativos
   - Objetivo: Índice de Margalef > 3.5
   - Mecánica única: Dispersión de semillas

3. **Equilibrio Acuático**
   - Especies: Libélulas + Peces + Plantas acuáticas
   - Objetivo: Controlar mosquitos sin eliminarlos
   - Teoría: Control biológico

4. **El Bosque Templado**
   - Múltiples especies interconectadas
   - Objetivo: Red trófica completa con 15+ especies
   - Desafío: Mantener equilibrio dinámico

#### Modo Sandbox
- Elige cualquier ecosistema inicial
- Experimenta sin restricciones de victoria
- Herramientas de análisis ecológico

#### Multijugador Competitivo
- 2-4 jugadores
- Cada uno gestiona una parte del ecosistema
- Gana quien contribuye más a la biodiversidad global
- **Cooperativo competitivo**: Todos ganan si el ecosistema prospera

### Fases del Juego

#### Fase 1: Establecimiento
- Elegir ubicación de base/nido
- Recursos iniciales limitados
- Primeras unidades/productores

#### Fase 2: Expansión
- Crecimiento de población
- Diversificación de especies
- Construcción de infraestructura ecológica

#### Fase 3: Equilibrio
- Mantenimiento de poblaciones
- Gestión de relaciones interespecíficas
- Optimización del índice de biodiversidad

#### Fase 4: Madurez (Endgame)
- Ecosistema autosostenible
- Máxima diversidad alcanzable
- Puntuación final calculada

## Interfaz de Usuario

### Panel de Información
- Índice de biodiversidad en tiempo real
- Contador de especies activas
- Alertas de desequilibrio (sobrepoblación, riesgo de extinción)

### Árbol de Tecnologías Ecológicas
- Mejoras de hábitat
- Relaciones simbióticas desbloqueables
- Adaptaciones evolutivas

### Mapa de Calor Ecológico
- Visualización de densidad de especies
- Corredores de migración
- Zonas de alta/baja diversidad

## Escenarios Detallados

### Escenario Ejemplo: "El Panal Dorado"

**Objetivo**: Crear una colonia de abejas próspera que polinice el área

**Mecánicas únicas**:
- Sistema de castas (obrera, zángano, reina)
- Producción de miel como recurso
- Polinización cruzada para activar crecimiento vegetal

**Condiciones de victoria**:
- 1000+ abejas
- 80% de flora local polinizada
- Índice de diversidad > 2.5
- Cero extinciones locales

**Desafíos**:
- Avispas depredadoras (controlar, no eliminar)
- Estacionalidad (invierno reduce recursos)
- Enfermedades de la colmena (gestionar sin pesticidas)

## Sistema de Progresión

### Logros Ecológicos
- **"Jardinero Cósmico"**: Alcanzar índice de diversidad máximo
- **"Equilibrista"**: Mantener 10 especies sin extinciones por 30 minutos
- **"Dispersion Maestro"**: Activar hipótesis de Janzen-Connell exitosamente
- **"Guardián de la Biodiversidad"**: Completar campaña sin extinciones

### Estadísticas Persistentes
- Biodiversidad total acumulada
- Especies descubiertas
- Tiempo en estado de equilibrio
- Partidas sin extinciones

## Consideraciones Técnicas

### Motor Recomendado
- Godot Engine (gratuito, bueno para 2D/3D ligero)
- O Unity con enfoque en simulación

### IA de Ecosistema
- Sistemas basados en agentes para comportamiento individual
- Ecuaciones diferenciales para dinámica poblacional (Lotka-Volterra)
- Autómatas celulares para propagación vegetal

### Save System
- Estado completo del ecosistema
- Historial de poblaciones (gráficas de evolución)
- Replay system para analizar decisiones

## Próximos Pasos

1. Prototipo de mecánicas básicas (una especie, recursos simples)
2. Implementar sistema de índice de biodiversidad
3. Diseñar primer escenario tutorial
4. Crear assets temporales (placeholders)
5. Testear bucle de juego principal
6. Iterar basado en feedback

---

*"La naturaleza no compite, coopera. El ganador es aquel que mejor se integra."*
