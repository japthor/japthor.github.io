/* site.js: navigation, project dialogs and scroll reveal. No dependencies. */
(function () {
	"use strict";

	var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

	/* header: solid once the page scrolls */
	var header = document.querySelector(".site-header");
	var root = document.documentElement;
	var jobLists = document.querySelectorAll(".jobs");
	var ticking = false;
	function update() {
		ticking = false;
		header.classList.toggle("is-scrolled", window.scrollY > 24);
		if (spied) spyUpdate();
		var max = root.scrollHeight - window.innerHeight;
		root.style.setProperty("--p", max > 0 ? (window.scrollY / max).toFixed(4) : 0);  // top progress bar
		jobLists.forEach(function (list) {  // timeline lines fill as you read down
			var r = list.getBoundingClientRect();
			var tp = Math.min(1, Math.max(0, (window.innerHeight * (window.innerWidth <= 860 ? 0.7 : 0.72) - r.top) / r.height));
			list.style.setProperty("--tp", tp.toFixed(4));
			var tip = 8 + tp * (r.height - 16);  // where the red line ends, in px from the top of the list
			list.querySelectorAll(".job").forEach(function (job) {  // a node lights when the line reaches it
				job.classList.toggle("is-lit", tp > 0 && tip >= job.getBoundingClientRect().top - r.top + 8);
			});
		});
	}
	function onScroll() { if (!ticking) { ticking = true; window.requestAnimationFrame(update); } }
	window.addEventListener("scroll", onScroll, { passive: true });
	window.addEventListener("resize", onScroll);
	update();

	/* hero + contact: red glow follows the pointer (mouse only) */
	if (!reduceMotion && window.matchMedia("(hover: hover) and (pointer: fine)").matches) {
		[".hero", ".section-contact"].forEach(function (sel) {
			var box = document.querySelector(sel);
			if (!box) return;
			box.addEventListener("pointermove", function (e) {
				var r = box.getBoundingClientRect();
				var x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
				box.style.setProperty("--mx", (x * 100).toFixed(1) + "%");
				box.style.setProperty("--my", (y * 100).toFixed(1) + "%");
				box.style.setProperty("--px", (x * 2 - 1).toFixed(3));
				box.style.setProperty("--py", (y * 2 - 1).toFixed(3));
			});
		});
	}

	/* mobile menu */
	var toggle = document.querySelector(".nav-toggle");
	var nav = document.getElementById("site-nav");
	function setMenu(open) {
		toggle.setAttribute("aria-expanded", String(open));
		nav.classList.toggle("is-open", open);
		header.classList.toggle("menu-open", open);
	}
	toggle.addEventListener("click", function () { setMenu(toggle.getAttribute("aria-expanded") !== "true"); });
	nav.addEventListener("click", function (e) { if (e.target.closest("a")) setMenu(false); });
	document.addEventListener("click", function (e) {  // tapping anywhere outside the open menu closes it
		if (nav.classList.contains("is-open") && !nav.contains(e.target) && !toggle.contains(e.target)) setMenu(false);
	});
	document.addEventListener("keydown", function (e) { if (e.key === "Escape" && nav.classList.contains("is-open")) { setMenu(false); toggle.focus(); } });

	/* highlight the section in view */
	var links = Array.prototype.slice.call(nav.querySelectorAll('a[href^="#"]'));
	var spyLock = 0;
	function setActive(id) { links.forEach(function (a) { a.classList.toggle("is-active", a.getAttribute("href") === "#" + id); }); }
	/* a click lights its link at once; the scroll spy stays quiet until the jump has settled */
	links.forEach(function (a) { a.addEventListener("click", function () { setActive(a.getAttribute("href").slice(1)); clearTimeout(spyLock); spyLock = setTimeout(function () { spyLock = 0; spyUpdate(); }, 900); }); });
	/* scroll spy: the linked section that crosses 45% of the screen height is the current one (checked on every scroll frame, see update) */
	var spied = links.map(function (a) { return document.querySelector(a.getAttribute("href")); }).filter(Boolean);
	function spyUpdate() {
		if (spyLock) return;
		var line = window.innerHeight * 0.45, current = spied[0];
		spied.forEach(function (sec) { if (sec.getBoundingClientRect().top <= line) current = sec; });  // last section that started above the line (Education counts as Experience)
		if (window.innerHeight + window.scrollY >= root.scrollHeight - 2) current = spied[spied.length - 1];  // bottom of the page: Contact
		setActive(current.id);
	}
	spyUpdate();

	/* reveal cards and jobs once as they enter; stagger within a row */
	if ("IntersectionObserver" in window) {  // with reduced motion the CSS keeps the fade and drops the movement
		document.documentElement.classList.add("js-reveal");
		if (!reduceMotion) document.querySelectorAll(".cards [data-reveal]").forEach(function (el, i) { el.style.transitionDelay = ((i % 4) * 60) + "ms"; });
		var revealer = new IntersectionObserver(function (entries) {
			entries.forEach(function (entry) {
				if (!entry.isIntersecting) return;
				entry.target.classList.add("is-visible");
				revealer.unobserve(entry.target);
			});
		}, { rootMargin: "0px 0px 14% 0px" });
		document.querySelectorAll("[data-reveal]").forEach(function (el) { revealer.observe(el); });
	}

	// Phone stays out of the HTML source: decoded on click, then dials on touch devices.
	document.querySelectorAll(".phone-btn").forEach(function (btn) {
		btn.addEventListener("click", function () {
			var num = atob(btn.getAttribute("data-p"));
			btn.querySelector("span").textContent = num;
			if (window.matchMedia("(pointer: coarse)").matches) window.location.href = "tel:" + num.replace(/\s/g, "");
		});
	});

	/* box grids (technologies, skills): the last box stretches to close the final row, so none sits alone */
	var boxLists = document.querySelectorAll(".tech:not(.tech--wide), .cells");
	function fitBoxes() {
		boxLists.forEach(function (ul) {
			var items = ul.children;
			Array.prototype.forEach.call(items, function (li) { li.style.gridColumn = ""; });
			// on phones the technology boxes already pair up through .is-wide
			if (ul.classList.contains("tech") && window.innerWidth <= 560) return;
			var cols = getComputedStyle(ul).gridTemplateColumns.split(" ").length, rest = items.length % cols;
			if (rest && items.length > cols) items[items.length - 1].style.gridColumn = "span " + (cols - rest + 1);
		});
	}
	fitBoxes();
	window.addEventListener("resize", function () { window.requestAnimationFrame(fitBoxes); });

	/* references: reveal on click */
	document.querySelectorAll(".ref-btn").forEach(function (btn) {
		btn.addEventListener("click", function () {
			btn.querySelector("span").textContent = "On request";
			window.location.href = "mailto:" + btn.getAttribute("data-mail") + "?subject=" + encodeURIComponent("References request");
		});
	});

	/* project dialogs */
	var lastTrigger = null;
	function openDialog(id, trigger) {
		var dlg = document.getElementById(id);
		if (!dlg || typeof dlg.showModal !== "function") return;
		lastTrigger = trigger || document.querySelector('[data-open="' + id + '"]');
		dlg.showModal();  // modals open from the centre of the screen
		try { history.replaceState(null, "", "#" + id.slice(4)); } catch (e) {}  // shareable link to this project
		document.body.style.overflow = "hidden";
	}
	function closeDialog(dlg) {
		if (!dlg.open || dlg.classList.contains("is-closing")) return;
		if (reduceMotion) { dlg.close(); return; }
		dlg.classList.add("is-closing");
		window.setTimeout(function () { dlg.classList.remove("is-closing"); dlg.close(); }, 150);
	}
	document.querySelectorAll("[data-open]").forEach(function (btn) {
		btn.addEventListener("click", function () {
			openDialog(btn.getAttribute("data-open"), btn);
		});
		function warm() {  // fetch the dialog image as soon as the card is approached, so the dialog opens with it ready
			var img = document.querySelector("#" + btn.getAttribute("data-open") + " .dlg-media img");
			if (img) img.loading = "eager";
		}
		["pointerenter", "focus", "touchstart"].forEach(function (ev) { btn.addEventListener(ev, warm, { once: true, passive: true }); });
	});
	document.querySelectorAll("[data-step]").forEach(function (btn) {  // previous / next project
		btn.addEventListener("click", function () {
			btn.closest("dialog").close();
			openDialog(btn.getAttribute("data-step"));
		});
	});
	document.querySelectorAll("dialog.dlg").forEach(function (dlg) {
		var sx = 0, sy = 0;  // swipe left / right to step between projects (touch)
		dlg.addEventListener("touchstart", function (e) { sx = e.touches[0].clientX; sy = e.touches[0].clientY; }, { passive: true });
		dlg.addEventListener("touchend", function (e) {
			var dx = e.changedTouches[0].clientX - sx, dy = e.changedTouches[0].clientY - sy;
			if (Math.abs(dx) < 60 || Math.abs(dx) < Math.abs(dy) * 1.5) return;
			var steps = dlg.querySelectorAll("[data-step]");  // [previous, next]
			if (steps.length === 2) steps[dx < 0 ? 1 : 0].click();
		}, { passive: true });
		dlg.addEventListener("click", function (e) {
			if (e.target === dlg || e.target.closest("[data-close]")) closeDialog(dlg);  // backdrop click or close button
		});
		dlg.addEventListener("cancel", function (e) { e.preventDefault(); closeDialog(dlg); });  // Esc, animated
		dlg.addEventListener("keydown", function (e) {  // left / right arrow keys step between projects
			if ((e.key !== "ArrowLeft" && e.key !== "ArrowRight") || e.altKey || e.ctrlKey || e.metaKey) return;
			var steps = dlg.querySelectorAll("[data-step]");
			if (steps.length !== 2) return;
			e.preventDefault();
			steps[e.key === "ArrowRight" ? 1 : 0].click();
		});
		dlg.addEventListener("close", function () {
			if (document.querySelector("dialog.dlg[open]")) return;  // stepping to another project
			document.body.style.overflow = "";
			try { history.replaceState(null, "", location.pathname + location.search); } catch (e) {}
			if (lastTrigger) lastTrigger.focus({ preventScroll: true });
		});
	});
	/* a link such as portfolio.html#monopoly-go opens that project */
	function openFromHash() { var id = "dlg-" + location.hash.slice(1); if (location.hash.length > 1 && document.getElementById(id) && !document.querySelector("dialog.dlg[open]")) openDialog(id); }
	openFromHash();
	window.addEventListener("hashchange", openFromHash);
	/* footer: current year, so the copyright never goes stale between rebuilds */
	document.querySelectorAll(".year").forEach(function (el) { el.textContent = new Date().getFullYear(); });
	/* contact: local time in Seville */
	var clock = document.querySelector(".local-time");
	if (clock && window.Intl && Intl.DateTimeFormat) {
		var fmt = new Intl.DateTimeFormat("en-GB", { hour: "2-digit", minute: "2-digit", timeZone: "Europe/Madrid" });
		var tick = function () { clock.textContent = fmt.format(new Date()); };
		tick();
		setInterval(tick, 30000);
	}
})();
