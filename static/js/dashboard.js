function updateDashboard() {


    fetch("/api/stats")

    .then(response => response.json())

    .then(data => {


        // System Status

        document.getElementById(
            "system-status-text"
        ).innerText = data.status;



        // Total Detections

        document.getElementById(
            "total-detections"
        ).innerText = data.total_detections;



        // Active Cameras

        document.getElementById(
            "active-cameras"
        ).innerText = data.active_cameras;



        // Mask Violations

        document.getElementById(
            "mask-violations"
        ).innerText = data.no_mask_count;



    })


    .catch(error => {

        console.log(
            "Dashboard update failed:",
            error
        );

    });


}




// Update dashboard every second

setInterval(
    updateDashboard,
    1000
);



// Load immediately

updateDashboard();

function updateIncidents(){


    fetch("/api/incidents")

    .then(response => response.json())

    .then(data => {


        let filter =
        document.getElementById(
            "incident-filter"
        ).value;



        let filteredData = data;



        if(filter !== "all"){


            filteredData = data.filter(item => {


                return item.status.toLowerCase() === filter;


            });


        }



        let table =
        document.querySelector(
            ".incident-table tbody"
        );



        table.innerHTML = "";



        if(filteredData.length === 0){


            table.innerHTML = `

            <tr>

                <td colspan="4" style="text-align:center;padding:40px;">

                    No incidents found.

                </td>

            </tr>

            `;


            return;

        }



        filteredData.forEach(item => {


            table.innerHTML += `

            <tr>

                <td>${item.time}</td>

                <td>${item.source}</td>

                <td>
                    ${item.status}
                </td>

                <td>
                    ${item.confidence}%
                </td>


            </tr>

            `;


        });


    });


}




setInterval(

    updateIncidents,

    1000

);


updateIncidents();

document
.getElementById("incident-filter")
.addEventListener(
    "change",
    updateIncidents
);