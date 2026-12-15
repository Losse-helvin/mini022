// Menus de navigation partagés : un état central pour les interactions souris,
// clavier et tactile. La structure <details>/<summary> reste fonctionnelle sans JS.
(() => {
  "use strict";

  const navigation = document.querySelector(".main-navigation");
  if (!navigation) return;

  const menus = Array.from(navigation.querySelectorAll(":scope > details.nav-menu"));
  if (menus.length === 0) return;

  let activeMenu = menus.find((menu) => menu.open) || null;

  const summaryFor = (menu) => menu.querySelector(":scope > summary");

  function reflectState(menu, expanded) {
    const summary = summaryFor(menu);
    if (summary) summary.setAttribute("aria-expanded", String(expanded));
  }

  function positionPanel(menu) {
    const summary = summaryFor(menu);
    const panel = menu.querySelector(":scope > .mega-menu");
    if (!summary || !panel || !navigation.isConnected || !menu.isConnected) return;

    const triggerRect = summary.getBoundingClientRect();
    const headerInner = navigation.closest(".header-inner");
    const headerStyles = headerInner ? window.getComputedStyle(headerInner) : null;
    const gutter = Number.parseFloat(headerStyles?.paddingInlineStart || "") || 20;
    const rootFontSize = Number.parseFloat(
      window.getComputedStyle(document.documentElement).fontSize || "16",
    ) || 16;
    const viewportWidth = document.documentElement.clientWidth || window.innerWidth;
    const viewportHeight = window.innerHeight;
    const panelWidth = Math.max(0, Math.min(60 * rootFontSize, viewportWidth - 2 * gutter));
    const left = Math.max(gutter, Math.min(triggerRect.left, viewportWidth - gutter - panelWidth));
    const top = Math.max(0, triggerRect.bottom + 8);
    const availableHeight = Math.max(80, viewportHeight - top - gutter);

    panel.style.setProperty("--menu-left", `${left}px`);
    panel.style.setProperty("--menu-top", `${top}px`);
    panel.style.setProperty("--menu-width", `${panelWidth}px`);
    panel.style.setProperty("--menu-available-height", `${availableHeight}px`);
  }

  function setOpenMenu(nextMenu) {
    for (const menu of menus) {
      const shouldOpen = menu === nextMenu;
      if (menu.open !== shouldOpen) menu.open = shouldOpen;
      reflectState(menu, shouldOpen);
    }
    activeMenu = nextMenu;
    if (activeMenu) positionPanel(activeMenu);
  }

  function closeMenus({ restoreFocus = false } = {}) {
    const previouslyActive = activeMenu || menus.find((menu) => menu.open) || null;
    for (const menu of menus) {
      if (menu.open) menu.open = false;
      reflectState(menu, false);
    }
    activeMenu = null;
    if (restoreFocus && previouslyActive) summaryFor(previouslyActive)?.focus();
  }

  // Keep state coherent if a browser/native details toggle changes a menu outside
  // the delegated click path (for example, assistive technology activation).
  for (const menu of menus) {
    menu.addEventListener("toggle", () => {
      reflectState(menu, menu.open);
      if (menu.open) {
        activeMenu = menu;
        for (const other of menus) {
          if (other !== menu && other.open) {
            other.open = false;
            reflectState(other, false);
          }
        }
        positionPanel(menu);
      } else if (activeMenu === menu) {
        activeMenu = null;
      }
    });
  }

  // Keep the panel anchored to its trigger and inside the viewport after reflow.
  const repositionActivePanel = () => {
    if (activeMenu) positionPanel(activeMenu);
  };
  window.addEventListener("resize", repositionActivePanel, { passive: true });
  window.addEventListener("scroll", repositionActivePanel, { passive: true, capture: true });

  // One delegated handler owns menu clicks and outside-click dismissal.
  document.addEventListener("click", (event) => {
    const target = event.target instanceof Element ? event.target : null;
    if (!target) return;

    const summary = target.closest(".main-navigation > .nav-menu > summary");
    const menu = summary?.closest("details.nav-menu");
    if (summary && menu && navigation.contains(menu)) {
      // Prevent the independent native <details> toggles from stacking menus.
      event.preventDefault();
      setOpenMenu(menu.open ? null : menu);
      return;
    }

    const clickedMenu = target.closest(".main-navigation > .nav-menu");
    const clickedLink = target.closest(".mega-menu a[href]");
    if (clickedLink || (activeMenu && (!clickedMenu || clickedMenu !== activeMenu))) {
      closeMenus();
      return;
    }

    if (!navigation.contains(target)) closeMenus();
  });

  // Moving keyboard focus out of an open disclosure also dismisses it.
  document.addEventListener("focusin", (event) => {
    const target = event.target instanceof Element ? event.target : null;
    if (activeMenu && (!target || !activeMenu.contains(target))) closeMenus();
  });

  document.addEventListener("keydown", (event) => {
    if (event.key !== "Escape" || !activeMenu) return;
    event.preventDefault();
    closeMenus({ restoreFocus: true });
  });

  // Support pages rendered with one disclosure already open.
  for (const menu of menus) reflectState(menu, menu.open);
  if (activeMenu) setOpenMenu(activeMenu);
})();
