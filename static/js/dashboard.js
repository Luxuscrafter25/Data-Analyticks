const $ = (id) => document.getElementById(id);
const state = {
  page: 1,
  perPage: 12,
  search: "",
  pages: 1,
  trend: null,
  category: null,
};
const money = (n) =>
  new Intl.NumberFormat("de-DE", { style: "currency", currency: "EUR" }).format(
    Number(n || 0),
  );
async function api(url, options = {}) {
  const r = await fetch(url, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  const d = await r.json();
  if (!r.ok) throw Error(d.error || "Request failed");
  return d;
}
function escapeHtml(v) {
  return String(v ?? "").replace(
    /[&<>"']/g,
    (c) =>
      ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[
        c
      ],
  );
}
function chart(id, labels, values, type = "line") {
  const ctx = $(id);
  return new Chart(ctx, {
    type,
    data: {
      labels,
      datasets: [
        {
          data: values,
          borderColor: "#176b51",
          backgroundColor:
            type === "doughnut"
              ? ["#176b51", "#70ad8d", "#b8d7c5", "#dcebe2", "#9bb9a8"]
              : "rgba(23,107,81,.12)",
          fill: type === "line",
          tension: 0.35,
          borderWidth: 2,
          pointRadius: 3,
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: { legend: { display: type === "doughnut", position: "bottom" } },
      scales:
        type === "doughnut"
          ? {}
          : {
              y: {
                beginAtZero: true,
                grid: { color: "#eef2ef" },
                ticks: { callback: (v) => "€" + v.toLocaleString("de-DE") },
              },
              x: { grid: { display: false } },
            },
    },
  });
}
async function loadOverview() {
  const [o, m, c] = await Promise.all([
    api("/api/v1/analytics/overview"),
    api("/api/v1/analytics/monthly"),
    api("/api/v1/analytics/breakdown/category"),
  ]);
  const x = o.data;
  $("revenue").textContent = money(x.revenue);
  $("orders").textContent = x.orders.toLocaleString("de-DE");
  $("units").textContent = x.units.toLocaleString("de-DE");
  $("average").textContent = money(x.average_order);
  if (state.trend) state.trend.destroy();
  if (state.category) state.category.destroy();
  state.trend = chart(
    "trendChart",
    m.data.map((v) => v.month),
    m.data.map((v) => v.revenue),
  );
  state.category = chart(
    "categoryChart",
    c.data.map((v) => v.label),
    c.data.map((v) => v.revenue),
    "doughnut",
  );
}
async function loadSales() {
  const q = new URLSearchParams({
    page: state.page,
    per_page: state.perPage,
    search: state.search,
  });
  const result = await api("/api/v1/sales?" + q);
  state.pages = result.pagination.pages || 1;
  $("salesRows").innerHTML = result.data
    .map(
      (s) =>
        `<tr><td>${escapeHtml(s.order_number)}</td><td>${s.order_date}</td><td>${escapeHtml(s.product)}</td><td>${escapeHtml(s.category)}</td><td>${escapeHtml(s.region)}</td><td>${s.quantity}</td><td class="money">${money(s.revenue)}</td><td><button class="delete" data-id="${s.id}" title="Delete">×</button></td></tr>`,
    )
    .join("");
  $("pageInfo").textContent =
    `Page ${result.pagination.page} of ${state.pages} · ${result.pagination.total} records`;
  $("prev").disabled = state.page <= 1;
  $("next").disabled = state.page >= state.pages;
}
async function refresh() {
  await Promise.all([loadOverview(), loadSales()]);
}
$("addOpen").onclick = () => ($("modal").hidden = false);
$("addClose").onclick = () => ($("modal").hidden = true);
$("modal").onclick = (e) => {
  if (e.target.id === "modal") $("modal").hidden = true;
};
$("saleForm").onsubmit = async (e) => {
  e.preventDefault();
  const payload = Object.fromEntries(new FormData(e.target));
  try {
    await api("/api/v1/sales", {
      method: "POST",
      body: JSON.stringify(payload),
    });
    e.target.reset();
    $("modal").hidden = true;
    $("formError").textContent = "";
    await refresh();
  } catch (err) {
    $("formError").textContent = err.message;
  }
};
$("salesRows").onclick = async (e) => {
  const b = e.target.closest("[data-id]");
  if (b && confirm("Delete this transaction?")) {
    await api("/api/v1/sales/" + b.dataset.id, { method: "DELETE" });
    await refresh();
  }
};
$("search").oninput = () => {
  state.search = $("search").value;
  state.page = 1;
  clearTimeout(window.searchTimer);
  window.searchTimer = setTimeout(loadSales, 250);
};
$("prev").onclick = () => {
  state.page = Math.max(1, state.page - 1);
  loadSales();
};
$("next").onclick = () => {
  state.page = Math.min(state.pages, state.page + 1);
  loadSales();
};
const translations = {
  en: {
    revenue: "Total revenue",
    orders: "Orders",
    units: "Units sold",
    average: "Average order value",
    trend: "Revenue trend",
    mix: "Revenue by category",
    transactions: "Transactions",
  },
  de: {
    revenue: "Gesamtumsatz",
    orders: "Bestellungen",
    units: "Verkaufte Einheiten",
    average: "Durchschnittlicher Bestellwert",
    trend: "Umsatzentwicklung",
    mix: "Umsatz nach Kategorie",
    transactions: "Transaktionen",
  },
};
$("language").onchange = () => {
  const t = translations[$("language").value];
  document
    .querySelectorAll("[data-i18n]")
    .forEach((el) => (el.textContent = t[el.dataset.i18n]));
};
refresh().catch(console.error);
