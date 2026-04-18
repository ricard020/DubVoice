
"""
Configuration settings for the DubVoice application.
Stores UI constants, voice options, and application settings.
"""

# Window configuration
WINDOW_WIDTH = 650
WINDOW_HEIGHT = 400
APP_TITLE = "DubVoice - Plataforma de doblaje con IA para traducir videos"
APP_ID = 'dubvoice.app.gui.1.0'

# Color Palette (High Contrast)
BG_COLOR = "#121212"      # Very dark background
FG_COLOR = "#FFFFFF"      # Bright white text
ACCENT_COLOR = "#00E676"  # Neon green for main actions
BTN_BG = "#2C2C2C"        # Secondary button background
BTN_FG = "#03DAC6"        # Cyan text for secondary buttons

# Available Voices Mapping
AVAILABLE_VOICES = {
    "México (Dalia)": "es-MX-DaliaNeural",
    "México (Jorge)": "es-MX-JorgeNeural",
    "España (Álvaro)": "es-ES-AlvaroNeural",
    "España (Elvira)": "es-ES-ElviraNeural",
    "EE.UU (Alonso)": "es-US-AlonsoNeural"
}
