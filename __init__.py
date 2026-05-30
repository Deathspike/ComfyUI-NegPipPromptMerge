from .comfy.nodes import ClipProvider

NODE_CLASS_MAPPINGS = {
    "NegPipPromptMergeCLIP": ClipProvider,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "NegPipPromptMergeCLIP": "NegPiP Prompt Merge (CLIP)",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
