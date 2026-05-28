"""
🌿 Biodiversity Equilibrium - Launcher para Streamlit Cloud
Este archivo se coloca en la RAÍZ del repositorio para arreglar los imports.
"""

import sys
import os

# 1. Obtener la ruta absoluta de este archivo
base_dir = os.path.dirname(os.path.abspath(__file__))

# 2. Añadir la carpeta 'biodiversity-equilibrium' al path de Python
# Esto permite que los imports dentro de esa carpeta funcionen como si estuvieran en la raíz
project_dir = os.path.join(base_dir, "biodiversity-equilibrium")

if project_dir not in sys.path:
    sys.path.insert(0, project_dir)

# 3. Ahora podemos importar el escenario correctamente
# Como añadimos la carpeta al path, Python encontrará 'scenarios'
from scenarios.bee_hive_scenario import main

# 4. Ejecutar la aplicación
if __name__ == "__main__":
    main()