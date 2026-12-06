const $=id=>document.getElementById(id), euro=n=>new Intl.NumberFormat("de-DE",{style:"currency",currency:"EUR"}).format(n||0);
async function call(url,opts={}){let r=await fetch(url,{headers:{"Content-Type":"application/json"},...opts}),d=await r.json();if(!r.ok)throw Error(d.error||"Request failed");return d}
function safe(s){return String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]))}
async function load(){let [s,rows]=await Promise.all([call("/api/summary"),call("/api/sales")]);$("revenue").textContent=euro(s.totals.revenue);$("orders").textContent=s.totals.orders;$("units").textContent=s.totals.units;$("average").textContent=euro(s.totals.average_order);
let max=Math.max(1,...s.monthly.map(x=>x.revenue));$("monthly").innerHTML=s.monthly.map(x=>`<div class="bar" title="${euro(x.revenue)}" style="height:${Math.max(4,x.revenue/max*135)}px"><span>${safe(x.month)}</span></div>`).join("");
max=Math.max(1,...s.products.map(x=>x.revenue));$("products").innerHTML=s.products.map(x=>`<div class="rank"><div><span>${safe(x.product)}</span><b>${euro(x.revenue)}</b></div><div class="track"><i style="width:${x.revenue/max*100}%"></i></div></div>`).join("");
$("rows").innerHTML=rows.map(x=>`<tr><td>#${x.id}</td><td>${safe(x.order_date)}</td><td>${safe(x.product)}</td><td>${safe(x.region)}</td><td>${x.quantity}</td><td class="money">${euro(x.revenue)}</td><td><button class="del" data-id="${x.id}">×</button></td></tr>`).join("")}
$("open").onclick=()=>{$("modal").hidden=false};$("close").onclick=()=>{$("modal").hidden=true};
$("modal").onclick=e=>{if(e.target.id==="modal")$("modal").hidden=true};
$("form").onsubmit=async e=>{e.preventDefault();let data=Object.fromEntries(new FormData(e.target));try{await call("/api/sales",{method:"POST",body:JSON.stringify(data)});e.target.reset();$("modal").hidden=true;$("error").textContent="";await load()}catch(err){$("error").textContent=err.message}};
$("rows").onclick=async e=>{let b=e.target.closest("[data-id]");if(b&&confirm("Delete this sale?")){await call("/api/sales/"+b.dataset.id,{method:"DELETE"});load()}};
load().catch(e=>console.error(e));
