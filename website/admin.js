"use strict";
const login = document.getElementById("admin-login");
const keyInput = document.getElementById("admin-key");
const status = document.getElementById("admin-status");
const list = document.getElementById("request-list");
let adminKey = "";
const api = window.REQUESTS_API.replace(/\/$/, "");
function el(tag, className, value) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (value !== undefined) node.textContent = value;
  return node;
}
async function loadRequests(key) {
  status.textContent = "Loading requests…";
  const response = await fetch(api + "/api/requests", {headers:{Authorization:"Bearer " + key}});
  const body = await response.json();
  if (!response.ok) throw new Error(body.error || "Could not load requests.");
  list.replaceChildren();
  if (!body.requests.length) list.append(el("p", "empty-state", "No requests yet."));
  for (const request of body.requests) {
    const card = el("article", "admin-request");
    const head = el("div", "admin-request-head");
    head.append(el("h2", "", request.idea), el("time", "", new Date(request.createdAt).toLocaleString()));
    card.append(head);
    card.append(el("p", "admin-facts", request.category.replaceAll("_", " ") + " · " + request.useCase));
    if (request.details) card.append(el("p", "admin-details", request.details));
    if (request.attachment) {
      const download = el("button", "secondary compact", "Download example · " + request.attachment.name);
      download.type = "button";
      download.addEventListener("click", async () => {
        download.disabled = true;
        try {
          const fileResponse = await fetch(api + "/api/requests/" + encodeURIComponent(request.id) + "/attachment", {headers:{Authorization:"Bearer " + key}});
          if (!fileResponse.ok) throw new Error("Could not download the attachment.");
          const href = URL.createObjectURL(await fileResponse.blob());
          const anchor = document.createElement("a");
          anchor.href = href;
          anchor.download = request.attachment.name;
          anchor.click();
          URL.revokeObjectURL(href);
        } catch (error) { status.textContent = error.message; }
        finally { download.disabled = false; }
      });
      card.append(download);
    }
    list.append(card);
  }
  const logout = el("button", "secondary compact", "Lock requests");
  logout.type = "button";
  logout.addEventListener("click", () => { adminKey = ""; list.hidden = true; login.hidden = false; keyInput.value = ""; status.textContent = "Locked."; });
  list.prepend(el("p", "request-total", body.requests.length + (body.requests.length === 1 ? " request" : " requests")));
  list.append(logout);
  list.hidden = false;
  login.hidden = true;
  status.textContent = "";
}
login.addEventListener("submit", async event => {
  event.preventDefault();
  adminKey = keyInput.value;
  try { await loadRequests(adminKey); }
  catch (error) { adminKey = ""; status.textContent = error.message || "Could not load requests."; }
});
