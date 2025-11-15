"""
ControlNet Processor for Floor Plan Refinement
Currently a placeholder that passes through the image
Future: Can integrate actual ControlNet processing
"""

class ControlNetProcessor:
    """Processes generated images with ControlNet"""
    
    def __init__(self):
        self.enabled = False  # Set to True when implementing ControlNet
        self.controlnet_api_url = "http://localhost:7860/sdapi/v1/txt2img"
        self.controlnet_model = "control_canny_edge"
    
    def process(self, image_base64):
        """
        Process the generated image through ControlNet
        Currently returns the image as-is (pass-through)
        
        Args:
            image_base64: Base64 encoded image from Stable Diffusion
        
        Returns:
            Processed base64 image (currently same as input)
        """
        
        if not self.enabled:
            # Placeholder: just return the image as-is
            print("[CONTROLNET] ControlNet disabled - passing image through")
            return image_base64
        
        # TODO: Implement ControlNet processing here
        # Steps:
        # 1. Decode base64 to image
        # 2. Apply edge detection (Canny) to extract floor plan outline
        # 3. Send to ControlNet API with the original prompt
        # 4. Receive refined image
        # 5. Return as base64
        
        print("[CONTROLNET] Processing with ControlNet model:", self.controlnet_model)
        return image_base64
    
    def enable_controlnet(self, model_name="control_canny_edge"):
        """Enable ControlNet processing"""
        self.enabled = True
        self.controlnet_model = model_name
        print(f"[CONTROLNET] Enabled with model: {model_name}")
    
    def disable_controlnet(self):
        """Disable ControlNet processing"""
        self.enabled = False
        print("[CONTROLNET] Disabled")
