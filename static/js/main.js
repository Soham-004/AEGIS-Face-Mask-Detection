const button = document.getElementById("toggle-btn");
const sidebar = document.getElementById("sidebar");

if (button && sidebar) {
    button.addEventListener("click", () => {
        sidebar.classList.toggle("collapsed");
    });
}

const fileInput = document.getElementById("fileInput");

if (fileInput) {
    fileInput.addEventListener("change", function () {
        if (this.files.length > 0) {
            document.getElementById("selectedFile").innerText = this.files[0].name;
        }
    });
}
function updateDashboard() {

    fetch("/api/stats")

        .then(response => response.json())

        .then(data => {


            document.getElementById(
                "total-detections"
            ).innerText = data.total_detections;


            document.getElementById(
                "mask-count"
            ).innerText = data.mask_count;


            document.getElementById(
                "no-mask-count"
            ).innerText = data.no_mask_count;


            document.getElementById(
                "fps"
            ).innerText = data.fps;


            document.getElementById(
                "system-status"
            ).innerText = data.status;


        })

        .catch(error => {

            console.log(
                "Dashboard update error:",
                error
            );

        });

}



// Update every 1 second

setInterval(
    updateDashboard,
    1000
);


// Initial update

updateDashboard();