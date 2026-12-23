let confirmedList = [];

async function startAnalysis() {
    const input = document.getElementById('symptomInput').value;
    if(!input) {
        alert("Please enter some symptoms first.");
        return;
    }

    const btn = document.querySelector('button[onclick="startAnalysis()"]');
    const originalText = btn.innerHTML;
    btn.innerHTML = '<span class="spinner-border spinner-border-sm"></span>';
    btn.disabled = true;
    
    try {
        console.log("Sending symptoms:", input);
        
        const res = await fetch('/analyze_symptoms', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({symptoms: input})
        });

        if (!res.ok) throw new Error("Server Error");

        const data = await res.json();
        console.log("Received matches:", data.matched);
        
        showConfirmation(data.matched);

    } catch(e) {
        console.error(e);
        alert("Error connecting to server. Check console for details.");
    } finally {
        btn.innerHTML = originalText;
        btn.disabled = false;
    }
}

function showConfirmation(symptoms) {
    const container = document.getElementById('badgeContainer');
    container.innerHTML = '';
    confirmedList = symptoms; // Select all by default

    if(symptoms.length === 0) {
        container.innerHTML = '<p class="text-danger">No matching symptoms found in database. Try different words.</p>';
    } else {
        symptoms.forEach(sym => {
            const badge = document.createElement('span');
            badge.className = 'symptom-badge';
            badge.textContent = sym;
            badge.onclick = () => toggleSymptom(sym, badge);
            container.appendChild(badge);
        });
    }

    document.getElementById('confirmationSection').classList.remove('d-none');
    document.getElementById('resultsSection').classList.add('d-none');
}

function toggleSymptom(sym, el) {
    if(confirmedList.includes(sym)) {
        confirmedList = confirmedList.filter(s => s !== sym);
        el.classList.add('inactive');
    } else {
        confirmedList.push(sym);
        el.classList.remove('inactive');
    }
}

async function runPrediction() {
    const section = document.getElementById('resultsSection');
    const list = document.getElementById('resultsList');
    
    // Show simple loader
    list.innerHTML = '<div class="text-center py-5"><div class="spinner-border text-primary"></div></div>';
    section.classList.remove('d-none');

    try {
        const res = await fetch('/predict', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({final_symptoms: confirmedList})
        });

        if (!res.ok) throw new Error("Prediction Failed");

        const results = await res.json();
        renderResults(results);

    } catch(e) {
        list.innerHTML = '<div class="alert alert-danger">Analysis Failed. Please try again.</div>';
    }
}

function renderResults(results) {
    const list = document.getElementById('resultsList');
    list.innerHTML = '';

    results.forEach((item, index) => {
        const div = document.createElement('div');
        div.className = 'medical-card result-item p-3 d-flex align-items-center justify-content-between';
        
        div.innerHTML = `
            <div class="d-flex align-items-center gap-3">
                <span class="badge bg-light text-dark border">#${index+1}</span>
                <div>
                    <h5 class="mb-0 fw-bold">${item.disease}</h5>
                    <small class="text-muted">Confidence Score</small>
                </div>
            </div>
            
            <div class="d-flex align-items-center gap-4">
                <div class="text-end d-none d-md-block">
                    <div class="prob-bar-bg">
                        <div class="prob-bar-fill" style="width: ${item.probability}%"></div>
                    </div>
                    <small class="fw-bold text-primary">${item.probability}%</small>
                </div>
                <button class="btn btn-outline-primary btn-sm rounded-pill" onclick="consultDoctor('${item.disease}')">
                    Full Details
                </button>
            </div>
        `;
        list.appendChild(div);
    });
}

async function consultDoctor(disease) {
    const modal = new bootstrap.Modal(document.getElementById('infoModal'));
    document.getElementById('modalTitle').textContent = `Details: ${disease}`;
    document.getElementById('modalLoader').classList.remove('d-none');
    document.getElementById('modalText').classList.add('d-none');
    modal.show();

    try {
        const res = await fetch('/consult_doctor', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({disease: disease})
        });
        const data = await res.json();
        
        document.getElementById('modalText').textContent = data.info;
        document.getElementById('modalLoader').classList.add('d-none');
        document.getElementById('modalText').classList.remove('d-none');
    } catch(e) {
        document.getElementById('modalText').textContent = "Error fetching details.";
    }
}