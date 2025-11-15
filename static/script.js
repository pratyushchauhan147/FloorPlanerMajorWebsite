document.addEventListener('DOMContentLoaded', () => {

    /* ========= NEW AURORA MOUSE EFFECT ========= */
    const aurora = document.getElementById('mouse-aurora');
    if (aurora) {
        let mouseX = 0;
        let mouseY = 0;
        let glowX = 0;
        let glowY = 0;

        window.addEventListener('mousemove', (e) => {
            mouseX = e.clientX;
            mouseY = e.clientY;
        });

        // Linear interpolation function
        const lerp = (start, end, amt) => {
            return (1 - amt) * start + amt * end;
        };

        const animate = () => {
            // Use lerp to create a smooth, "trailing" effect
            glowX = lerp(glowX, mouseX, 0.07);
            glowY = lerp(glowY, mouseY, 0.07);

            // Use requestAnimationFrame for smooth animation
            window.requestAnimationFrame(() => {
                aurora.style.transform = `translate(${glowX}px, ${glowY}px) translate(-50%, -50%)`;
            });
            
            requestAnimationFrame(animate);
        };

        // Start the animation loop
        animate();
    }
    /* ========= END NEW AURORA EFFECT ========= */


    /* ========= Card & Mouse Glow (REMOVED) ========= */
    // const mainCard = document.querySelector("main");
    // const mouseGlow = document.getElementById("mouse-glow");
    /*
    if (mainCard && mouseGlow) {
        mainCard.addEventListener("mousemove", (e) => {
            const rect = mainCard.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;
            
            // Use requestAnimationFrame for smoother animation
            window.requestAnimationFrame(() => {
                mouseGlow.style.transform = `translate(${x}px, ${y}px) translate(-50%, -50%)`;
            });
        });

        mainCard.addEventListener("mouseenter", () => {
            mouseGlow.style.opacity = "1";
        });

        mainCard.addEventListener("mouseleave", () => {
            mouseGlow.style.opacity = "0";
        });
    }
    */

    // Form Elements
    const form = document.getElementById("floorPlanForm");
    const promptInput = document.getElementById("prompt");
    const promptLabel = document.querySelector("label[for='prompt']");
    const areaInput = document.getElementById("area");
    const roomsInput = document.getElementById("rooms");
    const bathroomsInput = document.getElementById("bathrooms");
    const balconyInput = document.getElementById("balcony");
    // const useTestApiInput = document.getElementById("useTestApi");
    const generateBtn = document.getElementById("generateBtn");

    // Results Elements
    const resultsSection = document.getElementById("resultsSection");
    
    // Loading State
    const loadingScreen = document.getElementById("loadingScreen");
    const loadingMessage = document.getElementById("loadingMessage");
    
    // Success State
    const resultsDisplay = document.getElementById("resultsDisplay");
    const generatedImage = document.getElementById("generatedImage");
    const downloadBtn = document.getElementById("downloadBtn");
    const retryBtn = document.getElementById("retryBtn"); // This is the "Generate Another" button

    // Error State
    const errorDisplay = document.getElementById("errorDisplay");
    const errorMessage = document.getElementById("errorMessage");
    const errorRetryBtn = document.getElementById("errorRetryBtn");

    let currentImageId = null;

    /* ========= FORM SUBMIT ========= */
    form.addEventListener("submit", (e) => {
        e.preventDefault();
        startGeneration();
    });

    retryBtn.addEventListener("click", () => {
        // "Generate Another" button logic
        // We can just re-submit the form with the same data
        startGeneration();
    });

    errorRetryBtn.addEventListener("click", startGeneration);

    downloadBtn.addEventListener("click", () => {
        if (currentImageId) {
            window.location.href = `/api/download/${currentImageId}`;
        }
    });

    /* ========= FORM VALIDATION RESET ========= */
    promptInput.addEventListener('input', () => {
        if (promptInput.value.trim()) {
            promptLabel.classList.remove('text-red-400');
            promptLabel.classList.add('text-blue-300');
            promptInput.classList.remove('border-red-500', 'focus:border-red-500');
        }
    });

    /* ========= UI STATE FUNCTIONS ========= */
    
    function showLoading() {
        resultsSection.classList.remove("hidden");
        loadingScreen.classList.remove("hidden");
        loadingScreen.classList.add("fade-up");
        
        resultsDisplay.classList.add("hidden");
        errorDisplay.classList.add("hidden");
        
        generateBtn.disabled = true;
        generateBtn.textContent = "Generating...";
        
        // Randomize loading message
        const messages = [
            "Generating floor plan...",
            "Consulting with AI architects...",
            "Drawing walls...",
            "Placing furniture (conceptually)...",
            "Finalizing blueprints...",
            "Reticulating splines..."
        ];
        loadingMessage.textContent = messages[Math.floor(Math.random() * messages.length)];
    }

    function showSuccess(imageId) {
        currentImageId = imageId;
        loadingScreen.classList.add("hidden");
        resultsDisplay.classList.remove("hidden");
        resultsDisplay.classList.add("fade-up");
        errorDisplay.classList.add("hidden");

        // Load the image data from the dedicated endpoint
        // (loadResult is awaited in startGeneration)
        
        generateBtn.disabled = false;
        generateBtn.textContent = "✨ Generate";
    }

    function showError(message = "An unknown error occurred.") {
        loadingScreen.classList.add("hidden");
        resultsDisplay.classList.add("hidden");
        errorDisplay.classList.remove("hidden");
        errorDisplay.classList.add("fade-up");
        
        errorMessage.textContent = message;
        
        generateBtn.disabled = false;
        generateBtn.textContent = "✨ Generate";
    }

    /* ========= MAIN GENERATION FUNCTION ========= */
    async function startGeneration() {
        const data = {
            prompt: promptInput.value,
            area: areaInput.value,
            rooms: roomsInput.value,
            bathrooms: bathroomsInput.value,
            balcony: balconyInput.checked ? "yes" : "no"
        };
        
        if (!data.prompt.trim()) {
            // Modern validation instead of alert
            promptLabel.classList.remove('text-blue-300');
            promptLabel.classList.add('text-red-400');
            promptInput.classList.add('border-red-500', 'focus:border-red-500');
            promptInput.focus();
            return;
        }

        showLoading();

        // Determine which API endpoint to use
        // const useTestApi = useTestApiInput.checked;
        // const apiUrl = useTestApi ? "/api/test-generate" : "/api/generate";
        
        // Using test-generate by default as per original file
        // To use the real one, change this to "/api/generate"
        const apiUrl = "/api/test-generate"; 
        // const apiUrl = "/api/generate"; // UNCOMMENT THIS FOR REAL GENERATION

        try {
            const response = await fetch(apiUrl, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(data)
            });

            const res = await response.json();

            if (response.status !== 200 || res.status !== "success") {
                throw new Error(res.message || "Failed to generate image.");
            }
            
            // Wait for the image to load before showing success
            await loadResult(res.image_id);
            showSuccess(res.image_id);

        } catch (err) {
            console.error("Generation Error:", err);
            showError(err.message);
        }
    }

    /* ========= LOAD GENERATED IMAGE ========= */
    async function loadResult(id) {
        try {
            const response = await fetch(`/api/image/${id}`);
            if (!response.ok) {
                throw new Error("Image data not found on server.");
            }
            const data = await response.json();
    
            if (data.error) {
                throw new Error(data.error);
            }

            // Pre-load image in memory before showing it
            return new Promise((resolve, reject) => {
                generatedImage.onload = () => {
                    generatedImage.classList.add("image-reveal");
                    resolve();
                };
                generatedImage.onerror = () => {
                    reject(new Error("Failed to load image data."));
                };
                generatedImage.src = `data:image/png;base64,${data.base64}`;
            });

        } catch (err) {
            console.error("Load Result Error:", err);
            showError(err.message); // Show error on the UI
            throw err; // Re-throw to stop the success path in startGeneration
        }
    }

});