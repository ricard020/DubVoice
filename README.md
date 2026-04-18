# DubVoice | Plataforma de Doblaje con IA

<img src="assets/logo/logo-png.png" width="200" alt="DubVoice Logo">

![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Platform](https://img.shields.io/badge/platform-Windows-lightgrey.svg)

DubVoice es una aplicacion de escritorio que automatiza el doblaje de videos utilizando Inteligencia Artificial. Combina tecnologias de reconocimiento de voz y sintesis (TTS) para generar doblajes sincronizados con voces neurales de alta calidad.

## Vista Previa

![Captura de pantalla](assets/images/screenshot.png)

## Caracteristicas Principales

- **Voces Neurales:** Utiliza Edge TTS para generar voces naturales en multiples variantes de espanol.
- **Sincronizacion Automatica:** Ajusta la velocidad del audio generado para coincidir con la duracion de los subtitulos.
- **Procesamiento Local:** Gestiona archivos temporales y la mezcla final directamente en tu equipo.
- **Interfaz Intuitiva:** Facilitando la seleccion de videos, subtitulos y voces desde una misma ventana.

## Requisitos

- Python 3.8 o superior.
- FFmpeg instalado y configurado en el PATH del sistema.

## Instalacion

1. Clona el repositorio o descarga los archivos.
2. Abre una terminal en la carpeta del proyecto.
3. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## Uso

1. Ejecuta la aplicacion:
   ```bash
   python main.py
   ```
2. Carga tu archivo de video y el archivo de subtitulos (SRT).
3. Elige la voz neural de tu preferencia entre las opciones disponibles.
4. Presiona el boton de doblar y espera a que el sistema procese el video final.

## Estructura del Proyecto

```text
Doblar/
├── main.py                    # Punto de entrada principal
├── requirements.txt           # Dependencias del proyecto
├── assets/                    # Recursos estaticos e iconos
├── src/                       # Codigo fuente principal
│   ├── core/                  # Engine de doblaje (TTS y Mixado)
│   ├── ui/                    # Interfaz grafica de usuario
│   └── utils/                 # Helpers del sistema
```

## Tecnologias Utilizadas

- [Python](https://www.python.org/)
- [Tkinter](https://docs.python.org/3/library/tkinter.html) - Interfaz grafica
- [Edge TTS](https://github.com/rany2/edge-tts) - Sintesis de voz neural
- [MoviePy](https://zulko.github.io/moviepy/) - Edicion de video y audio
- [FFmpeg](https://ffmpeg.org/) - Procesamiento multimedia de bajo nivel

## Licencia

Este proyecto es de uso libre para propositos educativos y personales.

## Autor

- **Ricardo** - [GitHub](https://github.com/[tu-usuario])
