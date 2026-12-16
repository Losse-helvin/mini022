// Subtle, progressive reveal for editorial sections. Content stays visible if motion is
// reduced, IntersectionObserver is unavailable, or JavaScript does not run.
(() => {
  const targets = document.querySelectorAll("[data-reveal='true']");
  const reduceMotion = window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;
  if (!targets.length || reduceMotion || !("IntersectionObserver" in window)) return;

  const observer = new IntersectionObserver((entries, activeObserver) => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      entry.target.classList.add("is-revealed");
      activeObserver.unobserve(entry.target);
    }
  }, { threshold: 0.12, rootMargin: "0px 0px -4% 0px" });

  for (const target of targets) {
    target.classList.add("reveal-pending");
    observer.observe(target);
  }
})();

// Navigation éditoriale à panneau unique. Les boutons natifs assurent l'activation
// clavier et tactile; un seul état central pilote le panneau et ses sous-rubriques.
(() => {
  "use strict";

  const navigation = document.querySelector(".main-navigation");
  const header = navigation?.closest(".site-header");
  const panel = header?.querySelector("#site-navigation-panel");
  if (!navigation || !header || !panel) return;

  const triggers = Array.from(navigation.querySelectorAll(".nav-trigger[data-menu-template]"));
  if (triggers.length === 0) return;

  const mobileQuery = window.matchMedia
    ? window.matchMedia("(max-width: 680px)")
    : { matches: window.innerWidth <= 680 };
  let activeTrigger = null;
  let lastMobileMode = mobileQuery.matches;
  let transitionToken = 0;

  function configureSubmenus(reset = false) {
    const isMobile = mobileQuery.matches;
    const modeChanged = isMobile !== lastMobileMode;
    if (!reset && !modeChanged) return;
    lastMobileMode = isMobile;

    for (const toggle of panel.querySelectorAll(".menu-group-toggle")) {
      const list = document.getElementById(toggle.getAttribute("aria-controls"));
      if (!list) continue;
      toggle.hidden = !isMobile;
      toggle.setAttribute("aria-expanded", "false");
      list.hidden = isMobile;
      const label = toggle.querySelector(".menu-toggle-label");
      if (label) label.textContent = "Ouvrir";
      const title = toggle.closest(".menu-group-heading")?.querySelector(".menu-group-title")?.textContent.trim();
      if (title) toggle.setAttribute("aria-label", `Ouvrir les sous-rubriques de ${title}`);
    }
  }

  function closePanel({ restoreFocus = false } = {}) {
    transitionToken += 1;
    const previousTrigger = activeTrigger;
    for (const trigger of triggers) trigger.setAttribute("aria-expanded", "false");
    activeTrigger = null;
    panel.classList.remove("is-open", "is-switching");
    panel.hidden = true;
    panel.removeAttribute("aria-labelledby");
    if (restoreFocus && previousTrigger) previousTrigger.focus();
  }

  function openPanel(trigger) {
    const template = document.getElementById(trigger.dataset.menuTemplate);
    if (!(template instanceof HTMLTemplateElement)) return;

    const replacing = !panel.hidden && activeTrigger !== null;
    const token = ++transitionToken;
    for (const candidate of triggers) {
      candidate.setAttribute("aria-expanded", String(candidate === trigger));
    }
    activeTrigger = trigger;
    panel.replaceChildren(template.content.cloneNode(true));
    panel.setAttribute("aria-labelledby", trigger.id);
    panel.hidden = false;
    configureSubmenus(true);

    if (replacing) {
      panel.classList.add("is-open", "is-switching");
      requestAnimationFrame(() => {
        if (token === transitionToken && activeTrigger === trigger) panel.classList.remove("is-switching");
      });
    } else {
      panel.classList.remove("is-switching", "is-open");
      requestAnimationFrame(() => {
        if (token === transitionToken && activeTrigger === trigger) panel.classList.add("is-open");
      });
    }
  }

  function toggleSubmenu(toggle) {
    if (!mobileQuery.matches || !panel.contains(toggle)) return;
    const list = document.getElementById(toggle.getAttribute("aria-controls"));
    if (!list) return;
    const shouldOpen = toggle.getAttribute("aria-expanded") !== "true";

    // Only one first-level branch is expanded in the mobile panel at a time.
    for (const other of panel.querySelectorAll(".menu-group-toggle")) {
      const otherList = document.getElementById(other.getAttribute("aria-controls"));
      const expanded = other === toggle && shouldOpen;
      other.setAttribute("aria-expanded", String(expanded));
      if (otherList) otherList.hidden = !expanded;
      const label = other.querySelector(".menu-toggle-label");
      if (label) label.textContent = expanded ? "Masquer" : "Ouvrir";
      const title = other.closest(".menu-group-heading")?.querySelector(".menu-group-title")?.textContent.trim();
      if (title) other.setAttribute("aria-label", `${expanded ? "Masquer" : "Ouvrir"} les sous-rubriques de ${title}`);
    }
  }

  // A single delegated click handler arbitrates parent and mobile branch controls.
  document.addEventListener("click", (event) => {
    const target = event.target instanceof Element ? event.target : null;
    if (!target) return;

    const trigger = target.closest(".nav-trigger[data-menu-template]");
    if (trigger && navigation.contains(trigger)) {
      event.preventDefault();
      if (activeTrigger === trigger) closePanel();
      else openPanel(trigger);
      return;
    }

    const submenuToggle = target.closest(".menu-group-toggle");
    if (submenuToggle && panel.contains(submenuToggle)) {
      event.preventDefault();
      toggleSubmenu(submenuToggle);
      return;
    }

    if (panel.contains(target)) {
      if (target.closest("a[href]")) closePanel();
      return;
    }

    closePanel();
  });

  // Tabbing away from the open panel dismisses it; its own links remain reachable.
  document.addEventListener("focusin", (event) => {
    if (!activeTrigger) return;
    const target = event.target instanceof Element ? event.target : null;
    if (target && (panel.contains(target) || triggers.includes(target.closest(".nav-trigger")))) return;
    closePanel();
  });

  document.addEventListener("keydown", (event) => {
    if (event.key !== "Escape" || !activeTrigger) return;
    event.preventDefault();
    closePanel({ restoreFocus: true });
  });

  window.addEventListener("resize", () => {
    configureSubmenus();
  }, { passive: true });

  // Optional deep link for reviewing one panel in isolation (for example ?menu=metiers).
  const requestedMenu = new URLSearchParams(window.location.search).get("menu");
  const requestedTrigger = triggers.find((trigger) => trigger.dataset.menuKey === requestedMenu);
  if (requestedTrigger) openPanel(requestedTrigger);
})();
