/**
 * auth.js - Shared authentication for Job Qwick
 * Must be loaded BEFORE any inline scripts that call getUser/setUser/logout
 */

// ── Auth Helpers ──────────────────────────────────────────────
function getUser() {
  try {
    const raw = localStorage.getItem("jq_user");
    return raw ? JSON.parse(raw) : null;
  } catch (e) { return null; }
}

function setUser(user) {
  localStorage.setItem("jq_user", JSON.stringify(user));
}

function logout() {
  localStorage.removeItem("jq_user");
  window.location.href = "index";
}

// ── Update Navbar Auth State ──────────────────────────────────
function updateNavAuth() {
  const user       = getUser();
  const userItem   = document.getElementById("userNavItem");
  const guestItems = document.getElementById("guestNavItems");
  const navUsername = document.getElementById("navUsername");

  if (user) {
    if (userItem)   userItem.style.display   = "block";
    if (guestItems) guestItems.style.display = "none";
    if (navUsername) navUsername.textContent = user.name || user.email;
  } else {
    if (userItem)   userItem.style.display   = "none";
    if (guestItems) guestItems.style.display = "flex";
  }
}

// Run on every page load
document.addEventListener("DOMContentLoaded", updateNavAuth);