"use strict";
const form = document.getElementById("request-form");
const categorySelect = document.getElementById("request-category");
const newCategoryRow = document.getElementById("new-category-row");
const newCategoryInput = document.getElementById("new-category");
const status = document.getElementById("request-status");
const allowedTypes = new Set(["image/png", "image/jpeg", "image/gif", "image/webp", "application/pdf"]);
const maxFileSize = 1024 * 1024;
categorySelect.addEventListener("change", () => {
  const needsName = categorySelect.value === "__new__";
  newCategoryRow.hidden = !needsName;
  newCategoryInput.required = needsName;
});
fetch("catalog.json").then(response => {
  if (!response.ok) throw new Error("Could not load categories");
  return response.json();
}).then(groups => {
  categorySelect.replaceChildren(new Option("Choose a category", ""));
  for (const group of groups) categorySelect.add(new Option(group.category.replaceAll("_", " "), group.category));
  categorySelect.add(new Option("Suggest a new category", "__new__"));
}).catch(() => {
  categorySelect.replaceChildren(new Option("Categories unavailable", ""));
  status.textContent = "The category list could not be loaded. Please try again later.";
});
form.addEventListener("submit", async event => {
  event.preventDefault();
  status.textContent = "";
  const file = form.elements.attachment.files[0];
  if (file && (file.size > maxFileSize || !allowedTypes.has(file.type))) {
    status.textContent = file.size > maxFileSize ? "The example file must be 1 MB or smaller." : "Choose a PNG, JPG, GIF, WebP or PDF file.";
    return;
  }
  if (!window.REQUESTS_API || window.REQUESTS_API.includes("example.workers.dev")) {
    status.textContent = "Requests are not connected yet. Please try again later.";
    return;
  }
  const button = form.querySelector('button[type="submit"]');
  button.disabled = true;
  status.textContent = "Sending your request…";
  const data = new FormData(form);
  if (categorySelect.value === "__new__") data.set("category", newCategoryInput.value.trim());
  try {
    const response = await fetch(window.REQUESTS_API.replace(/\/$/, "") + "/api/requests", {method:"POST", body:data});
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || "Request could not be sent.");
    form.reset();
    newCategoryRow.hidden = true;
    newCategoryInput.required = false;
    status.textContent = "Thanks! Your request has been sent for review.";
  } catch (error) {
    status.textContent = error.message || "Could not send your request. Please try again.";
  } finally {
    button.disabled = false;
  }
});
