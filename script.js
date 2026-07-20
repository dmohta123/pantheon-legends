// Filters the legend sections on the homepage by era, no page reload.
document.addEventListener("DOMContentLoaded", function () {
  var pills = document.querySelectorAll(".filter-pill");
  var sections = document.querySelectorAll(".legend-section");
  if (!pills.length || !sections.length) return;

  pills.forEach(function (pill) {
    pill.addEventListener("click", function () {
      pills.forEach(function (p) { p.classList.remove("is-active"); });
      pill.classList.add("is-active");
      var filter = pill.getAttribute("data-filter");
      sections.forEach(function (sec) {
        var match = filter === "all" || sec.getAttribute("data-section") === filter;
        sec.classList.toggle("is-hidden", !match);
      });
    });
  });
});
