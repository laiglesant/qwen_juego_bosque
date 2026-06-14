# 🚀 Cómo Publicar tu Juego en Streamlit Cloud

## Pasos para publicar y compartir tu juego:

### 1️⃣ Sube tu código a GitHub

Tu repositorio ya está en: https://github.com/laiglesant/qwen_juego_bosque

Asegúrate de que estos archivos estén en el repositorio:
- `app.py` (la aplicación web)
- `requirements.txt` (dependencias)
- `src/core/ecosystem_engine.py` (motor del juego)
- Toda la carpeta `src/`

### 2️⃣ Ve a Streamlit Cloud

1. Abre https://streamlit.io/cloud
2. Haz clic en **"New App"** o **"Deploy an app"**
3. Inicia sesión con tu cuenta de GitHub

### 3️⃣ Conecta tu Repositorio

1. Selecciona tu repositorio: `laiglesant/qwen_juego_bosque`
2. Elige la rama: `main` (o la rama donde tengas los cambios)
3. En **Main file path**, escribe: `app.py`
4. En **Python version**, selecciona: `3.10` o superior

### 4️⃣ Directorio de Trabajo

El `app.py` está en la **raíz** del repositorio y ya añade por sí mismo la
carpeta `biodiversity-equilibrium` al path de Python, así que **no necesitas**
configurar ningún directorio de trabajo especial.

> Nota: el `requirements.txt` con las dependencias está en
> `biodiversity-equilibrium/requirements.txt`. Si Streamlit Cloud no lo
> detecta automáticamente, cópialo también a la raíz del repositorio.

### 5️⃣ Despliega

Haz clic en **"Deploy!"** y espera unos minutos...

¡Listo! Obtendrás una URL como:
```
https://qwen-juego-bosque.streamlit.app
```

### 6️⃣ Comparte el Enlace

Puedes compartir ese enlace con cualquier persona. ¡Podrán jugar directamente desde su navegador!

---

## 🎮 Cómo Jugar (Instrucciones para los jugadores)

1. **Inicia una nueva partida** haciendo clic en "🚀 Iniciar Nueva Partida"
2. **Añade especies** desde el panel derecho
3. **Simula ticks** para ver cómo evoluciona el ecosistema
4. **Mantén el equilibrio**: evita sobrepoblaciones y extinciones
5. **Desbloquea nuevas especies** aumentando la biodiversidad
6. **Observa las gráficas** de evolución de poblaciones

### Índices de Biodiversidad

El juego calcula automáticamente:
- **Margalef**: Riqueza específica (más especies = mayor valor)
- **Shannon**: Diversidad considerando abundancia relativa
- **Simpson**: Probabilidad de encontrar especies diferentes
- **Equitatividad**: Qué tan uniformemente distribuidas están las especies

### Consejos Estratégicos

🌱 **Comienza con productores**: Hierbas, flores y árboles son la base
🐝 **Añade polinizadores**: Abejas y mariposas benefician a las plantas
🐞 **Control biológico**: Mariquitas controlan pulgones
🕷️ **Cadenas tróficas**: Conecta presas y depredadores
⚖️ **Equilibrio**: No dejes que una especie supere el 40% del total
❌ **Evita extinciones**: Cada extinción penaliza -50% tu puntuación

---

## 🔧 Ejecutar Localmente (para desarrollo)

```bash
# Desde la raíz del repositorio

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar la aplicación web
streamlit run app.py
```

Se abrirá automáticamente en: http://localhost:8501

---

## 📊 Características del Juego

✅ **Motor de simulación ecológica** basado en Lotka-Volterra
✅ **Índices de biodiversidad reales** (Margalef, Shannon, Simpson)
✅ **Sistema de desbloqueo progresivo** de especies
✅ **Alertas en tiempo real** de sobrepoblación y peligro
✅ **Gráficas de evolución** de poblaciones
✅ **Penalizaciones por extinción** para fomentar la conservación
✅ **Tutoriales integrados** sobre conceptos ecológicos

---

## 🌿 Teorías Ecológicas Implementadas

- **Índice de Margalef**: Mide riqueza específica
- **Hipótesis Janzen-Connell**: Control de plagas por diversidad
- **Control Biológico**: Depredadores regulan poblaciones
- **Mutualismo**: Relaciones beneficiosas entre especies
- **Redes Tróficas**: Cadenas alimentarias interconectadas

---

## 🎯 Próximas Mejoras (Roadmap)

- [ ] Escenarios múltiples (selva, desierto, océano)
- [ ] Modo multijugador competitivo/cooperativo
- [ ] Eventos aleatorios (sequías, incendios, enfermedades)
- [ ] Sistema de logros y medallas
- [ ] Guardado/carga de partidas
- [ ] Más especies y relaciones ecológicas
- [ ] Interfaz gráfica con animaciones
- [ ] Sonidos y música ambiental

---

## 📝 Licencia

Este proyecto es educativo y de código abierto. ¡Siéntete libre de modificarlo y mejorarlo!

---

**¡Disfruta creando ecosistemas equilibrados! 🦋🌸🌳**
