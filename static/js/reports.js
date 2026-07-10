function loadReports(url = "/api/reports") {
  fetch(url)
    .then((response) => response.json())

    .then((data) => {
      let table = document.getElementById("report-table");

      table.innerHTML = "";

      data.forEach((item) => {
        table.innerHTML += `

<tr>

<td>
${item.time}
</td>


<td>
${item.source}
</td>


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

function filterReports() {
  let date = document.getElementById("report-date").value;

  if (date) {
    loadReports("/api/reports?date=" + date);
  } else {
    loadReports();
  }
}

loadReports();

setInterval(
  loadReports,

  3000,
);
