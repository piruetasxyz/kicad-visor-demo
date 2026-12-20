# Configuración de kicad-visor para este repositorio. Solamente cambia lo que
# difiere de los valores por defecto de kicad-visor; el resto queda igual.
# El workflow la lee sola, y también es parte de la llave del caché.

# Solamente videos cuadrados (1080x1080), sin los horizontales ni los
# verticales: cada formato se renderiza por separado, así que con uno solo
# el render de los videos se demora un tercio del tiempo.
aspects = {"square": (1080, 1080)}
