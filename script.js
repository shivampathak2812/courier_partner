const BASE_URL = "http://localhost:8000";

// STEP 1: Check User
function checkUser() {
    const username = document.getElementById("checkUsername").value;

    fetch(`${BASE_URL}/checkuseractive?username=${username}`)
        .then(response => response.json())
        .then(data => {
            document.getElementById("checkResult").innerHTML =
                `<pre>${JSON.stringify(data, null, 2)}</pre>`;

            if (data.active === true) {
                document.getElementById("step1").classList.add("hidden");
                document.getElementById("step2").classList.remove("hidden");
                document.getElementById("courierUsername").value = username;
            }
        })
        .catch(error => {
            console.error(error);
            alert("Server error");
        });
}

// STEP 2: Get Courier
function getCourier() {
    const username = document.getElementById("courierUsername").value;
    const weight = document.getElementById("courierWeight").value;
    const price = document.getElementById("courierPrice").value;

    let url = `${BASE_URL}/courierpartner?username=${username}&weight=${weight}`;
    if (price) {
        url += `&price=${price}`;
    }

    fetch(url)
        .then(response => response.json())
        .then(data => {
            const result = document.getElementById("courierResult");
            result.innerHTML = "";

            if (data.message) {
                result.innerHTML = `<p>${data.message}</p>`;
                return;
            }

            data.forEach(item => {
                result.innerHTML += `
                    <div>
                        <b>${item.courierpartner}</b><br>
                        Weight: ${item.weight}<br>
                        Price: ₹${item.price}
                    </div>
                `;
            });
        })
        .catch(error => {
            console.error(error);
            alert("Server error");
        });
}
