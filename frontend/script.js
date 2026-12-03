const API_URL = "http://127.0.0.1:8000/predict";

const form = document.getElementById("predict-form");
const resultBox = document.getElementById("result");

form.addEventListener("submit", async function (event) {
  event.preventDefault();

  const person = {
    age: parseInt(document.getElementById("age").value),
    sex: document.getElementById("sex").value,
    bmi: parseFloat(document.getElementById("bmi").value),
    children: parseInt(document.getElementById("children").value),
    smoker: document.getElementById("smoker").value,
    region: document.getElementById("region").value
  };

  try {
    const response = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(person)
    });

    if (!response.ok) {
      throw new Error("Server error");
    }

    const data = await response.json();
    showResult("Estimated yearly cost:", "$" + data.predicted_cost.toLocaleString());

  } catch (error) {
    showError("Could not get a prediction. Is the server running?");
  }
});

function showResult(text, amount) {
  resultBox.className = "result";
  resultBox.innerHTML = text + "<strong>" + amount + "</strong>";
}

function showError(message) {
  resultBox.className = "result error";
  resultBox.textContent = message;
}
