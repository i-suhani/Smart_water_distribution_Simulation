function runSimulation() {
  fetch("http://127.0.0.1:5000/simulate")
    .then(res => res.json())
    .then(data => {
      let html = "";
      data.forEach(d => {
        html += `Hour ${d.hour} → Water Level: ${d.water_level}<br>`;
      });
      document.getElementById("output").innerHTML = html;
    });
}
