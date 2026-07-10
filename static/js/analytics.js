let dailyChart;
let weeklyChart;
let monthlyChart;
let violationChart;

function loadAnalytics() {
  fetch("/api/analytics")
    .then((response) => response.json())

    .then((data) => {
      // Cards

      document.getElementById("fps").innerText = data.fps;

      document.getElementById("compliance").innerText = data.compliance + "%";

      document.getElementById("violations").innerText = data.daily.no_mask;

      createDailyChart(data);

      createWeeklyChart(data);

      createMonthlyChart(data);

      createViolationChart(data);
    })

    .catch((error) => {
      console.log("Analytics error:", error);
    });
}

function createDailyChart(data) {
  if (dailyChart) dailyChart.destroy();

  dailyChart = new Chart(
    document.getElementById("dailyChart"),

    {
      type: "bar",

      data: {
        labels: ["Mask", "No Mask"],

        datasets: [
          {
            label: "Today Detection",

            data: [data.daily.mask, data.daily.no_mask],
          },
        ],
      },
    },
  );
}

function createWeeklyChart(data) {
  if (weeklyChart) weeklyChart.destroy();

  weeklyChart = new Chart(
    document.getElementById("weeklyChart"),

    {
      type: "bar",

      data: {
        labels: ["Mask", "No Mask"],

        datasets: [
          {
            label: "Weekly Detection",

            data: [data.weekly.mask, data.weekly.no_mask],
          },
        ],
      },
    },
  );
}

function createMonthlyChart(data) {
  if (monthlyChart) monthlyChart.destroy();

  monthlyChart = new Chart(
    document.getElementById("monthlyChart"),

    {
      type: "bar",

      data: {
        labels: ["Mask", "No Mask"],

        datasets: [
          {
            label: "Monthly Detection",

            data: [data.monthly.mask, data.monthly.no_mask],
          },
        ],
      },
    },
  );
}

function createViolationChart(data) {
  if (violationChart) violationChart.destroy();

  violationChart = new Chart(
    document.getElementById("violationChart"),

    {
      type: "line",

      data: {
        labels: data.violation_trend.map(
          (item, index) => "Detection " + (index + 1),
        ),

        datasets: [
          {
            label: "Violation Confidence",

            data: data.violation_trend,
          },
        ],
      },
    },
  );
}

setInterval(
  loadAnalytics,

  2000,
);

loadAnalytics();
