const socket = io();

// Haberleri ekle
socket.on("news", n => {
    const c = document.createElement("div");
    c.className = "card " + n.status;
    c.innerHTML = `
        <div class="source">${n.source} · ${n.time}</div>
        <h3>${n.title}</h3>
        <small>AI: ${n.status} (${n.score})</small><br>
        <a href="${n.url}" target="_blank">Habere git</a>
    `;
    document.getElementById("grid").prepend(c);
});

// Canlı kur güncelle
socket.on("rates", r => {
    document.getElementById("usd").innerText = r.USD;
    document.getElementById("eur").innerText = r.EUR;
    document.getElementById("altin").innerText = r.ALTIN;

    // Grafik güncelle
    if(window.chart){
        window.chart.data.datasets[0].data.push(r.USD);
        window.chart.data.datasets[1].data.push(r.EUR);
        window.chart.data.datasets[2].data.push(r.ALTIN);
        if(window.chart.data.labels.length>20) window.chart.data.labels.shift();
        window.chart.data.labels.push(new Date().toLocaleTimeString());
        window.chart.update();
    }
});
