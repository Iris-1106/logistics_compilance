let tripId = null;

// CREATE TRIP
async function createTrip() {
    const source = document.getElementById('source').value;
    const destination = document.getElementById('destination').value;

    try {
        const res = await fetch('http://127.0.0.1:5000/create-trip', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ source, destination })
        });

        const data = await res.json();

        if (data.trip_id) {
            tripId = data.trip_id;
            alert("Trip Created: " + tripId);
        } else {
            alert("Error: " + JSON.stringify(data));
        }

    } catch (err) {
        console.error(err);
        alert("Backend not reachable");
    }
}

// UPLOAD FILE
async function uploadFile() {
    if (!tripId) {
        alert("Create trip first!");
        return;
    }

    const fileInput = document.getElementById('file');

    if (fileInput.files.length === 0) {
        alert("Select a file!");
        return;
    }

    const formData = new FormData();
    formData.append('file', fileInput.files[0]);

    await fetch(`http://127.0.0.1:5000/upload/${tripId}`, {
        method: 'POST',
        body: formData
    });

    alert("File Uploaded");
}

// CHECK COMPLIANCE
async function checkCompliance() {
    if (!tripId) {
        alert("Create trip first!");
        return;
    }

    const res = await fetch(`http://127.0.0.1:5000/check/${tripId}`);
    const data = await res.json();

    document.getElementById('result').innerText =
        JSON.stringify(data, null, 2);
}