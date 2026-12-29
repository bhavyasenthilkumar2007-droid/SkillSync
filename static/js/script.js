
document.addEventListener("DOMContentLoaded", function () {

    // Show selected resume filename
    const resumeInput = document.getElementById("resume");
    const fileName = document.getElementById("file-name");

    if (resumeInput && fileName) {
        resumeInput.addEventListener("change", function () {
            if (resumeInput.files.length > 0) {
                const file = resumeInput.files[0];

                fileName.textContent = file.name;

                if (!file.name.toLowerCase().endsWith(".pdf")) {
                    alert("Please select a PDF file.");
                    resumeInput.value = "";
                    fileName.textContent = "No file selected";
                } else if (file.size > 5 * 1024 * 1024) {
                    alert("File size must be less than 5 MB.");
                    resumeInput.value = "";
                    fileName.textContent = "No file selected";
                }
            }
        });
    }

    // Auto hide flash messages
    const alerts = document.querySelectorAll(".alert");

    alerts.forEach(function (alertBox) {
        setTimeout(function () {
            alertBox.style.opacity = "0";
            alertBox.style.transition = "opacity 0.5s";

            setTimeout(function () {
                alertBox.remove();
            }, 500);

        }, 5000);
    });

});
