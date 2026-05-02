class ResolutionScaler:
    @classmethod
    def INPUT_TYPES(s):
        return {"required": {
            "width": ("INT", {"default": 512, "min": 1, "max": 16384, "step": 1}),
            "height": ("INT", {"default": 512, "min": 1, "max": 16384, "step": 1}),
            "scale": ("FLOAT", {"default": 1.0, "min": 0.01, "max": 10.0, "step": 0.001}),
        }}

    RETURN_TYPES = ("INT", "INT")
    RETURN_NAMES = ("width", "height")
    FUNCTION = "scale_resolution"
    CATEGORY = "utils/resolution"

    def scale_resolution(self, width, height, scale):
        new_width = max(8, round(width * scale / 8) * 8)
        new_height = max(8, round(height * scale / 8) * 8)
        return (new_width, new_height)

NODE_CLASS_MAPPINGS = {
    "ResolutionScaler": ResolutionScaler
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "ResolutionScaler": "Resolution Scaler"
}
