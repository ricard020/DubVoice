
import ctypes
import os

def set_app_user_model_id(app_id: str):
    """
    Sets the App User Model ID so that the icon is displayed correctly in the taskbar.
    This works on Windows.
    """
    if os.name == 'nt':
        try:
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(app_id)
        except Exception:
            pass
