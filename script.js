const BASE_URL = " https://aubri-vitriform-pseudoinvalidly.ngrok-free.dev";

// STEP 1: Check User
function checkUser() {
    const username = document.getElementById("checkUsername").value;

    fetch(`${BASE_URL}/checkuseractive?username=${username}`, {
        headers: {
            "ngrok-skip-browser-warning": "true"
        }
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("checkResult").innerHTML =
            `<pre>${JSON.stringify(data, null, 2)}</pre>`;

        if (data.active === true) {
            document.getElementById("step1").classList.add("hidden");
            document.getElementById("step2").classList.remove("hidden");
            document.getElementById("courierUsername").value = username;
        }
    })
    .catch(err => {
        console.error(err);
        alert("Server error");
    });
}

// STEP 2: Get Courier
function getCourier() {
    const username = document.getElementById("courierUsername").value;
    const weight = document.getElementById("courierWeight").value;
    const price = document.getElementById("courierPrice").value;

    let url = `${BASE_URL}/courierpartner?username=${username}&weight=${weight}`;
    if (price) url += `&price=${price}`;

    fetch(url, {
        headers: {
            "ngrok-skip-browser-warning": "true"
        }
    })
    .then(res => res.json())
    .then(data => {
        const result = document.getElementById("courierResult");
        result.innerHTML = "";

        if (data.message) {
            result.innerHTML = `<p class="error">${data.message}</p>`;
            return;
        }

        data.forEach(c => {
            result.innerHTML += `
                <div class="courier-card">
                    <b>${c.courierpartner}</b><br>
                    Weight: ${c.weight}<br>
                    Price: ₹${c.price}
                </div>
            `;
        });
    })
    .catch(err => {
        console.error(err);
        alert("Server error");
    });
}
