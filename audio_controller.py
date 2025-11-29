import platform

IS_WINDOWS = platform.system() == 'Windows'

if IS_WINDOWS:
    try:
        from comtypes import CLSCTX_ALL
        from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
        import ctypes
        from ctypes import POINTER, cast
        from comtypes import GUID
    except Exception as e:
        raise ImportError('pycaw or comtypes is required on windows to control system volume. Install with: pip install pycaw comtypes') from e

class AudioController:
    def __init__(self):
        if not IS_WINDOWS:
            raise EnvironmentError('AudioController only supports Windows via pycaw')
        devices = AudioUtilities.GetSpeakers()
        interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        self.volume = cast(interface, POINTER(IAudioEndpointVolume))

    def get_volume(self) -> float:
        return float(self.volume.GetMasterVolumeLevelScaler())

    def set_volume(self, value: float):
        v = min(max(value, 0.0), 1.0)
        self.volume.SetMasterVolumeLevelScaler(v, None)