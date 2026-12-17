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

// Search every route exported by the site's page inventory.
(() => {
  "use strict";

  const form = document.querySelector(".insurance-search");
  const input = form?.querySelector("input[type='search']");
  const list = form?.querySelector(".insurance-search-results");
  const status = form?.querySelector(".insurance-search-status");
  const searchTemplate = document.getElementById("site-search-index");
  if (!form || !input || !list || !status || !(searchTemplate instanceof HTMLTemplateElement)) return;

  const normalize = (value) => value
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLocaleLowerCase("fr")
    .replace(/[’']/g, " ")
    .replace(/[^a-z0-9]+/g, " ")
    .trim();

  const items = Array.from(searchTemplate.content.querySelectorAll("a[href]")).map((link) => {
    const label = link.textContent.trim().replace(/\s+/g, " ");
    const href = link.getAttribute("href");
    const context = link.dataset.searchContext || "";
    return {
      label,
      context,
      href,
      searchText: normalize(link.dataset.searchText || `${label} ${href || ""}`),
    };
  }).filter((item, index, all) => item.label && item.href && all.findIndex((candidate) => candidate.href === item.href) === index);

  let activeIndex = -1;

  function closeSuggestions() {
    list.hidden = true;
    list.replaceChildren();
    input.setAttribute("aria-expanded", "false");
    input.removeAttribute("aria-activedescendant");
    activeIndex = -1;
  }

  function setActive(index) {
    const options = Array.from(list.querySelectorAll("a[role='option']"));
    if (!options.length) return;
    activeIndex = (index + options.length) % options.length;
    options.forEach((option, optionIndex) => {
      option.setAttribute("aria-selected", String(optionIndex === activeIndex));
    });
    input.setAttribute("aria-activedescendant", options[activeIndex].id);
    options[activeIndex].scrollIntoView({ block: "nearest" });
  }

  function renderSuggestions() {
    const query = normalize(input.value);
    list.replaceChildren();
    activeIndex = -1;
    input.removeAttribute("aria-activedescendant");

    if (!query) {
      closeSuggestions();
      status.textContent = "";
      return;
    }

    const matches = items
      .map((item, index) => ({ ...item, index, rank: item.searchText === query ? 0 : item.searchText.startsWith(query) ? 1 : item.searchText.includes(query) ? 2 : 3 }))
      .filter((item) => item.rank < 3)
      .sort((a, b) => a.rank - b.rank || a.index - b.index)
      .slice(0, 8);

    if (!matches.length) {
      closeSuggestions();
      status.textContent = "Aucune page ne correspond à cette recherche.";
      return;
    }

    for (const [index, item] of matches.entries()) {
      const wrapper = document.createElement("li");
      wrapper.setAttribute("role", "presentation");
      const option = document.createElement("a");
      option.id = `${list.id}-option-${index}`;
      option.href = item.href;
      option.setAttribute("role", "option");
      option.setAttribute("aria-selected", "false");
      option.setAttribute("aria-label", item.context ? `${item.label} — ${item.context}` : item.label);
      option.tabIndex = -1;
      const title = document.createElement("span");
      title.className = "insurance-search-result-title";
      title.textContent = item.label;
      option.append(title);
      if (item.context) {
        const context = document.createElement("span");
        context.className = "insurance-search-result-context";
        context.textContent = item.context;
        option.append(context);
      }
      wrapper.append(option);
      list.append(wrapper);
    }

    list.hidden = false;
    input.setAttribute("aria-expanded", "true");
    status.textContent = `${matches.length} suggestion${matches.length > 1 ? "s" : ""} disponible${matches.length > 1 ? "s" : ""}.`;
  }

  function openFirstSuggestion() {
    const options = list.querySelectorAll("a[role='option']");
    if (!options.length) return false;
    const selected = options[activeIndex >= 0 ? activeIndex : 0];
    window.location.assign(selected.href);
    return true;
  }

  input.addEventListener("input", renderSuggestions);
  input.addEventListener("focus", () => {
    if (input.value.trim()) renderSuggestions();
  });
  input.addEventListener("keydown", (event) => {
    const options = list.querySelectorAll("a[role='option']");
    if (event.key === "ArrowDown" && options.length) {
      event.preventDefault();
      setActive(activeIndex + 1);
    } else if (event.key === "ArrowUp" && options.length) {
      event.preventDefault();
      setActive(activeIndex < 0 ? options.length - 1 : activeIndex - 1);
    } else if (event.key === "Escape" && !list.hidden) {
      event.preventDefault();
      closeSuggestions();
    }
  });

  list.addEventListener("pointerover", (event) => {
    const option = event.target instanceof Element ? event.target.closest("a[role='option']") : null;
    if (!option) return;
    const index = Array.from(list.querySelectorAll("a[role='option']")).indexOf(option);
    if (index >= 0) setActive(index);
  });

  form.addEventListener("submit", (event) => {
    event.preventDefault();
    if (!input.value.trim()) {
      input.focus();
      status.textContent = "Saisissez un terme pour afficher des suggestions.";
      return;
    }
    if (!list.hidden && openFirstSuggestion()) return;
    renderSuggestions();
    openFirstSuggestion();
  });

  document.addEventListener("click", (event) => {
    if (!form.contains(event.target)) closeSuggestions();
  });
  document.addEventListener("focusin", (event) => {
    if (!form.contains(event.target)) closeSuggestions();
  });
})();
