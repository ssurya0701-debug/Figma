
document.addEventListener("DOMContentLoaded", function () {

    const form = document.getElementById("registrationForm");

    if (form) {
        form.addEventListener("submit", function (event) {

            const name = form.elements["name"].value.trim();
            const email = form.elements["email"].value.trim();
            const phone = form.elements["phone"].value.trim();

            if (name === "" || email === "" || phone === "") {
                alert("Please fill in all the required fields.");
                event.preventDefault();
                return;
            }

            if (!/^[0-9]{10}$/.test(phone)) {
                alert("Please enter a valid 10-digit phone number.");
                event.preventDefault();
            }
        });
    }

});
