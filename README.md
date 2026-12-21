# kicad-visor-demo

## About

A working example of [kicad-visor](https://github.com/piruetasxyz/kicad-visor) by [piruetas](https://piruetas.xyz): on every push to `main`, a GitHub Actions workflow exports every KiCad project in this repository (schematics, board layers, 3D renders and seamlessly looping turntable videos) and publishes them as a website: <https://piruetas.xyz/kicad-visor-demo/>. Each board keeps its own license (see below).

## Acerca de

Ejemplo de [kicad-visor](https://github.com/piruetasxyz/kicad-visor), de [piruetas](https://piruetas.xyz). Cada vez que se hace push a `main`, un workflow de GitHub Actions exporta todos los proyectos KiCad de este repositorio y los publica como sitio web en <https://piruetas.xyz/kicad-visor-demo/>.

Por cada placa, el sitio muestra:

- el esquemático, en svg, png, jpg y pdf.
- la placa en 2D: frente, reverso, cobre y cada capa por separado.
- renders 3D: arriba, abajo, isométricas y perspectiva.
- videos turntable que se repiten sin cortes, en formato cuadrado (1080x1080), sobre distintos colores de fondo.

## Placas

| placa | qué es | revisiones | repositorio |
|-------|--------|------------|-------------|
| [ataconso](https://github.com/piruetasxyz/ataconso) | generador de tonos escalonados ("Atari Punk Console"), parte de popusintes: un 555 astable dispara uno monoestable; rev-c en formato eurorack con NA556 y TL072 | rev-b, rev-c | [piruetasxyz/ataconso](https://github.com/piruetasxyz/ataconso) |
| [atenu](https://github.com/piruetasxyz/atenu) | atenuador pasivo doble eurorack, parte de popusintes: 2 canales con entrada, potenciómetro y salida | rev-a, rev-b | [piruetasxyz/atenu](https://github.com/piruetasxyz/atenu) |
| [chufe](https://github.com/piruetasxyz/chufe) | fuente de alimentación eurorack: entrada de 12 V DC, salidas ±12V y +5V | rev-a, rev-b | [piruetasxyz/chufe](https://github.com/piruetasxyz/chufe) |
| [chufebu](https://github.com/piruetasxyz/chufebu) | bus de alimentación eurorack: 5 headers de 16 pines en bus, con ±12V, +5V, CV y GATE | rev-a, rev-b | [piruetasxyz/chufebu](https://github.com/piruetasxyz/chufebu) |
| [cuatrera](https://github.com/piruetasxyz/cuatrera) | placa para aprender a combinar componentes en serie y en paralelo: 10 circuitos de 4 componentes, cada uno medido entre A y B | rev-a | [piruetasxyz/cuatrera](https://github.com/piruetasxyz/cuatrera) |
| [frambu](https://github.com/piruetasxyz/frambu) | placa de desarrollo con el microcontrolador RP2040, flash de 16 MB, USB-C y pines compatibles con la Raspberry Pi Pico | rev-a | [piruetasxyz/frambu](https://github.com/piruetasxyz/frambu) |
| [plexo](https://github.com/piruetasxyz/plexo) | multiplexor de 6 potenciómetros para Raspberry Pi Pico, con un 74HC4051: los lee con una sola entrada analógica | rev-a | [piruetasxyz/plexo](https://github.com/piruetasxyz/plexo) |
| [resistera](https://github.com/piruetasxyz/resistera) | placa para ordenar, guardar y aprender a leer resistencias de agujero pasante, con su leyenda del código de colores | rev-a, rev-b | [piruetasxyz/resistera](https://github.com/piruetasxyz/resistera) |
| [suma](https://github.com/piruetasxyz/suma) | mezclador eurorack, parte de popusintes: 3 entradas con potenciómetro sumadas en 1 salida, con un TL072 | rev-a, rev-b | [piruetasxyz/suma](https://github.com/piruetasxyz/suma) |

Cada placa es un submódulo de git que apunta a su propio repositorio, fijado a un commit: el sitio solamente cambia cuando se actualiza ese commit. Para clonar este repositorio con las placas:

```bash
git clone --recurse-submodules https://github.com/piruetasxyz/kicad-visor-demo.git
```

Para actualizar una placa a la última versión de su repositorio, y después hacer commit del cambio:

```bash
git submodule update --remote chufebu
```

Para actualizar todas, `git submodule update --remote`. Para agregar una placa nueva, `git submodule add https://github.com/piruetasxyz/<placa>.git <placa>`.

No hace falta `--recursive`: los submódulos de las placas (en `terceros/`) son modelos SPICE y paneles, que la exportación no usa.

## Cómo funciona

El workflow está en [.github/workflows/kicad-visor.yml](.github/workflows/kicad-visor.yml). Corre dentro de la imagen oficial `kicad/kicad:10.0-full` (KiCad 10 con sus modelos 3D) y usa la [acción de GitHub de kicad-visor](https://github.com/piruetasxyz/kicad-visor#github-action), que instala kicad-visor y las fuentes, recupera los cuadros de los videos del caché y ejecuta:

```bash
kicad-visor export . --output _site --only schematic,pcb,render,turntable
```

La acción instala las tipografías del serigrafiado, para que los renders y los videos las muestren: Talagante, que es privada y viene del secreto `FUENTE_TALAGANTE` de la organización; y Dosis e IBM Plex Mono SemiBold, de Google Fonts. Si falta alguna, el workflow falla en vez de reemplazarla sin avisar. Las fuentes son parte de la llave del caché, así que si cambian se vuelven a renderizar los videos.

El resultado se publica directamente en GitHub Pages, sin hacer commit de los renders. Los frames de los videos quedan en caché entre ejecuciones: la primera vez se demora varios minutos por placa, y después solamente se vuelven a renderizar las placas que cambian.

Para usarlo con tus propias placas, sigue las instrucciones de [kicad-visor](https://github.com/piruetasxyz/kicad-visor#publishing-to-github-pages).

## Licencias

Cada placa conserva la licencia de su repositorio: ver el `LICENSE.md` de cada uno. En ataconso, atenu, chufe, chufebu, frambu y suma, el hardware está bajo CERN-OHL-P-2.0 y la documentación bajo CC-BY-SA-4.0, con componentes de terceros bajo sus propias licencias, detalladas en cada `LICENSE.md`.

## Acerca de piruetas

[piruetas](https://piruetas.xyz) es un estudio de arte chileno fundado en 2022 por [montoyamoraga](https://montoyamoraga.io), con base en Santiago de Chile.

- web: [piruetas.xyz](https://piruetas.xyz)
- github: [github.com/piruetasxyz](https://github.com/piruetasxyz)
- instagram: [@piruetas.xyz](https://instagram.com/piruetas.xyz)
