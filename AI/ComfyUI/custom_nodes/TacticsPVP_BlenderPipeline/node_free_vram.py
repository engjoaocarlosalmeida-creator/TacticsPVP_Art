import gc, ctypes, torch, comfy.model_management as mm

class AnyType(str):
    def __ne__(self, __value: object) -> bool:
        return False

ANY = AnyType("*")

class TacticsFreeVRAM:
    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {"passthrough": (ANY,)}}

    RETURN_TYPES = (ANY,)
    RETURN_NAMES = ("passthrough",)
    FUNCTION = "free_vram"
    CATEGORY = "Tactics-PvP/Utils"

    def free_vram(self, **kwargs):
        mm.unload_all_models()
        mm.soft_empty_cache()
        gc.collect()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
            torch.cuda.ipc_collect()
        try:
            ctypes.windll.psapi.EmptyWorkingSet(ctypes.windll.kernel32.GetCurrentProcess())
        except Exception:
            pass
        val = kwargs.get("passthrough", next(iter(kwargs.values()), None))
        return (val,)
