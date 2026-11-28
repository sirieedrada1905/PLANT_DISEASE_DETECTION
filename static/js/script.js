
// GET HTML ELEMENTS
const imageInput = document.getElementById("imageInput");
const browseBtn = document.getElementById("browseBtn");
const uploadArea = document.getElementById("uploadArea");

const previewContainer = document.getElementById("previewContainer");
const imagePreview = document.getElementById("imagePreview");
const removeBtn = document.getElementById("removeBtn");

const predictBtn = document.getElementById("predictBtn");
const loadingMessage = document.getElementById("loadingMessage");
const errorMessage = document.getElementById("errorMessage");

const resultCard = document.getElementById("resultCard");

const plantName = document.getElementById("plantName");
const diseaseName = document.getElementById("diseaseName");
const diseaseStatus = document.getElementById("diseaseStatus");
const confidenceValue = document.getElementById("confidenceValue");
const confidenceBar = document.getElementById("confidenceBar");
const topPredictions = document.getElementById("topPredictions");

// REMEDIES ELEMENTS
const viewRemediesBtn = document.getElementById("viewRemediesBtn");
const remediesSection = document.getElementById("remediesSection");

const remedyDiseaseName = document.getElementById("remedyDiseaseName");
const remedySymptoms = document.getElementById("remedySymptoms");
const remedyCauses = document.getElementById("remedyCauses");
const remedyPrevention = document.getElementById("remedyPrevention");
const remedyTreatment = document.getElementById("remedyTreatment");


// CONFIGURATION
const MAX_FILE_SIZE = 5 * 1024 * 1024;
const ALLOWED_TYPES = ["image/jpeg", "image/png"];

let selectedFile = null;
let currentPredictedClass = null;


// OPEN FILE SELECTOR
browseBtn.addEventListener("click", () => {
    imageInput.click();
});


// HANDLE FILE SELECTION
imageInput.addEventListener("change", (event) => {

    const file = event.target.files[0];

    if (file) {
        handleImage(file);
    }
});


// VALIDATE AND PREVIEW IMAGE
function handleImage(file) {

    clearMessages();
    resultCard.hidden = true;

    viewRemediesBtn.hidden = true;
    remediesSection.hidden = true;

    currentPredictedClass = null;

    if (!ALLOWED_TYPES.includes(file.type)) {
        showError("Please upload a JPG, JPEG or PNG image.");
        return;
    }

    if (file.size > MAX_FILE_SIZE) {
        showError("Image size must be below 5 MB.");
        return;
    }

    selectedFile = file;

    const reader = new FileReader();

    reader.onload = function(event) {

        imagePreview.src = event.target.result;

        uploadArea.hidden = true;
        previewContainer.hidden = false;

        predictBtn.disabled = false;
    };

    reader.onerror = function() {
        showError("Unable to read this image. Please try another file.");
    };

    reader.readAsDataURL(file);
}


// REMOVE SELECTED IMAGE
removeBtn.addEventListener("click", () => {

    selectedFile = null;
    currentPredictedClass = null;

    imageInput.value = "";
    imagePreview.src = "";

    previewContainer.hidden = true;
    uploadArea.hidden = false;

    predictBtn.disabled = true;

    resultCard.hidden = true;
    viewRemediesBtn.hidden = true;
    remediesSection.hidden = true;

    clearMessages();
});


// DRAG AND DROP
uploadArea.addEventListener("dragover", (event) => {

    event.preventDefault();

    uploadArea.classList.add("drag-over");
});

uploadArea.addEventListener("dragleave", () => {

    uploadArea.classList.remove("drag-over");
});

uploadArea.addEventListener("drop", (event) => {

    event.preventDefault();

    uploadArea.classList.remove("drag-over");

    const file = event.dataTransfer.files[0];

    if (file) {
        handleImage(file);
    }
});


// PREDICT BUTTON
predictBtn.addEventListener("click", async () => {

    if (!selectedFile) {
        showError("Please select an image first.");
        return;
    }

    clearMessages();

    resultCard.hidden = true;
    viewRemediesBtn.hidden = true;
    remediesSection.hidden = true;

    currentPredictedClass = null;

    loadingMessage.hidden = false;

    predictBtn.disabled = true;
    browseBtn.disabled = true;

    const formData = new FormData();

    formData.append("image", selectedFile);

    try {

        const response = await fetch("/predict", {
            method: "POST",
            body: formData
        });

        const responseText = await response.text();

console.log("Status:", response.status);
console.log("Response:", responseText);

let data;

try {
    data = JSON.parse(responseText);
} catch (error) {
    throw new Error(
        "Server returned HTML instead of JSON. Check Flask terminal."
    );
}

        if (!response.ok || !data.success) {
            throw new Error(
                data.error || "Prediction failed. Please try again."
            );
        }

        displayResults(data);

    }

    catch (error) {

        showError(
            error.message || "Unable to connect to the prediction server."
        );

    }

    finally {

        loadingMessage.hidden = true;

        predictBtn.disabled = !selectedFile;
        browseBtn.disabled = false;
    }
});


// DISPLAY PREDICTION RESULTS
function displayResults(data) {

    plantName.textContent = "Plant: " + data.plant;

    diseaseName.textContent = data.disease;

    diseaseStatus.textContent = data.status;

    confidenceValue.textContent =
        data.confidence.toFixed(2) + "%";

    confidenceBar.style.width =
        data.confidence + "%";


    // HEALTHY / DISEASE STATUS COLORS
    if (data.is_healthy) {

        diseaseStatus.style.background = "#e2f6e8";
        diseaseStatus.style.color = "#218344";

    } else {

        diseaseStatus.style.background = "#ffebe7";
        diseaseStatus.style.color = "#b53e2e";
    }


    // TOP 3 PREDICTIONS
    topPredictions.innerHTML = "";

    data.top_predictions.forEach((prediction) => {

        const item = document.createElement("div");

        item.className = "prediction-item";

        const disease = document.createElement("span");
        disease.textContent = prediction.disease;

        const confidence = document.createElement("strong");
        confidence.textContent =
            prediction.confidence.toFixed(2) + "%";

        item.appendChild(disease);
        item.appendChild(confidence);

        topPredictions.appendChild(item);

    });


    // SAVE PREDICTED CLASS FOR REMEDIES
    currentPredictedClass = data.predicted_class;

    // SHOW VIEW REMEDIES BUTTON
    viewRemediesBtn.hidden = false;

    remediesSection.hidden = true;


    resultCard.hidden = false;

    resultCard.scrollIntoView({
        behavior: "smooth",
        block: "center"
    });
}


// VIEW REMEDIES BUTTON
async function viewRemedies() {

    if (!currentPredictedClass) {
        showError("Please analyze an image first.");
        return;
    }

    viewRemediesBtn.disabled = true;
    viewRemediesBtn.textContent = "Loading Remedies...";

    clearMessages();

    try {

        const response = await fetch("/remedies", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                predicted_class: currentPredictedClass
            })

        });

        const data = await response.json();

        if (!response.ok || !data.success) {
            throw new Error(
                data.message || "Unable to load remedies."
            );
        }

        const info = data.remedies;

        // DISPLAY DISEASE NAME
        remedyDiseaseName.textContent = data.disease;

        // DISPLAY SYMPTOMS
        remedySymptoms.textContent = info.symptoms;

        // DISPLAY CAUSES
        remedyCauses.textContent = info.causes;


        // DISPLAY PREVENTION
        remedyPrevention.innerHTML = "";

        info.prevention.forEach((item) => {

            const li = document.createElement("li");

            li.textContent = item;

            remedyPrevention.appendChild(li);

        });


        // DISPLAY TREATMENT
        remedyTreatment.innerHTML = "";

        info.treatment.forEach((item) => {

            const li = document.createElement("li");

            li.textContent = item;

            remedyTreatment.appendChild(li);

        });


        // SHOW REMEDIES SECTION
        remediesSection.hidden = false;

        remediesSection.scrollIntoView({
            behavior: "smooth",
            block: "start"
        });

    }

    catch (error) {

        showError(
            error.message || "Unable to load disease remedies."
        );

    }

    finally {

        viewRemediesBtn.disabled = false;
        viewRemediesBtn.textContent = "🌿 View Remedies";
    }
}


// ERROR MESSAGE
function showError(message) {

    errorMessage.textContent = message;

    errorMessage.hidden = false;
}


// CLEAR MESSAGES
function clearMessages() {

    errorMessage.hidden = true;
    errorMessage.textContent = "";

    loadingMessage.hidden = true;
}
