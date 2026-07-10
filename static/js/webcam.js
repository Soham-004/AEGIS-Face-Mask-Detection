function startCamera() {
  fetch("/start-camera")
    .then((response) => response.json())

    .then((data) => {
      console.log(data);

      document.getElementById("camera-feed").src = "/video-feed";

      document.getElementById("camera-feed").style.display = "block";

      document.getElementById("camera-placeholder").style.display = "none";

      document.getElementById("camera-status").innerText = "ONLINE";
    })

    .catch((error) => {
      console.log("Camera start error:", error);
    });
}

function stopCamera() {
  fetch("/stop-camera")
    .then((response) => response.json())

    .then((data) => {
      console.log(data);

      document.getElementById("camera-feed").src = "";

      document.getElementById("camera-feed").style.display = "none";

      document.getElementById("camera-placeholder").style.display = "block";

      document.getElementById("camera-status").innerText = "OFFLINE";
    });
}

function startDetection() {
  fetch("/start-detection")
    .then((response) => response.json())

    .then((data) => {
      console.log(data);

      document.getElementById("detection-status").innerText = "ACTIVE";
    });
}

function stopDetection() {
  fetch("/stop-detection")
    .then((response) => response.json())

    .then((data) => {
      console.log(data);

      document.getElementById("detection-status").innerText = "STOPPED";
    });
}

function captureSnapshot() {
  fetch("/capture-snapshot")
    .then((response) => response.json())

    .then((data) => {
      console.log(data);
    });
}
function updateWebcamStats() {
  fetch("/api/webcam-stats")
    .then((response) => response.json())

    .then((data) => {
      document.getElementById("camera-status").innerText = data.status;

      document.getElementById("detection-status").innerText =
        data.detection_status;

      document.getElementById("prediction").innerText = data.prediction;

      document.getElementById("confidence").innerText = data.confidence + "%";

      document.getElementById("fps-counter").innerText = data.fps;

      document.getElementById("frame-count").innerText = data.frames_processed;
    });
}

setInterval(updateWebcamStats, 1000);

function updateDetectionLog() {
  fetch("/api/incidents")
    .then((response) => response.json())

    .then((data) => {
      let table = document.getElementById("detection-table-body");

      table.innerHTML = "";

      if (data.length === 0) {
        table.innerHTML = `

<tr>

<td colspan="4">

Waiting for camera...

</td>

</tr>

`;

        return;
      }

      data.forEach((item) => {
        let statusClass = item.status.toLowerCase() == "mask" ? "green" : "red";

        table.innerHTML += `

<tr>

<td>
${item.time}
</td>


<td>
${item.camera}
</td>


<td>

<span class="status-mask ${statusClass}">

${item.status}

</span>

</td>


<td>

${item.confidence}%

</td>


</tr>

`;
      });
    });
}

setInterval(updateDetectionLog, 1000);

updateDetectionLog();
