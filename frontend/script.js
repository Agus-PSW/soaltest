const BACKEND_URL = "http://localhost:8000";

async function search() {
  const query = document.getElementById("query").value;
  const res = await fetch(`${BACKEND_URL}/places?query=${encodeURIComponent(query)}`);
  const data = await res.json();
  const container = document.getElementById("results");
  container.innerHTML = "";

  if (data.results.length === 0) {
    container.innerHTML = "<p>Tidak ditemukan hasil.</p>";
    return;
  }

  data.results.forEach(place => {
    const div = document.createElement("div");
    div.className = "place";
    div.innerHTML = `
      <strong>${place.name}</strong><br>
      📍 ${place.address || "Alamat tidak tersedia"}<br>
      ⭐ ${place.rating || "-"}<br>
      <a href="${place.maps_link}" target="_blank">Lihat di Google Maps</a><br>
    `;
    div.addEventListener("click", () => {
      const mapFrame = document.getElementById("mapFrame");
      mapFrame.src = `https://www.google.com/maps/embed/v1/place?key=YOUR_EMBED_API_KEY&q=${encodeURIComponent(place.name)}`;
    });
    container.appendChild(div);
  });
}
