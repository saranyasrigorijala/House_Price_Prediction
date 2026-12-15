const predictionForm = document.getElementById("prediction-form");
const resultBox = document.getElementById("prediction-result");
const priceDisplay = document.getElementById("predicted-price");
const errorMessage = document.getElementById("error-message");
if(predictionForm){
predictionForm.addEventListener("submit", async function(event) {
    event.preventDefault();
    errorMessage.hidden = true;
    resultBox.hidden = true;
    const longitude = parseFloat(document.getElementById("longitude").value);
const latitude = parseFloat(document.getElementById("latitude").value);
const median_house_age = parseFloat(document.getElementById("median-house-age").value);
const total_rooms = parseFloat(document.getElementById("total-rooms").value);
const total_bedrooms = parseFloat(document.getElementById("total-bedrooms").value);
const population = parseFloat(document.getElementById("population").value);
const households = parseFloat(document.getElementById("households").value);
const median_income = parseFloat(document.getElementById("median-income").value);
const ocean_proximity = document.getElementById("ocean-proximity").value;

const propertyData = {
    longitude: longitude,
    latitude: latitude,
    median_house_age: median_house_age,
    total_rooms: total_rooms,
    total_bedrooms: total_bedrooms,
    population: population,
    households: households,
    median_income: median_income,
    ocean_proximity: ocean_proximity
};
try{
const response = await fetch(
    "http://127.0.0.1:8000/property-details",
    {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(propertyData)
    }
);
if (!response.ok) {
    const errorData = await response.json();
    throw new Error(
        errorData.detail || "Failed to submit property details"
    );
}
const result = await response.json();
resultBox.hidden = false;
priceDisplay.textContent = "$" + result.predicted_price.toFixed(2);
} 
catch (error) {
    console.error("Error:", error);

    errorMessage.textContent =
    error instanceof TypeError
    ? "Unable to connect to the server. Please try again."
    : error.message;
    errorMessage.hidden = false;

    resultBox.hidden = true;}
});
}
