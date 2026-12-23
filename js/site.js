(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];

  /* menu ponsel */
  const burger = $(".burger"), menu = $("#menu");
  if (burger && menu) {
    const set = (open) => { menu.classList.toggle("open", open); burger.setAttribute("aria-expanded", String(open)); };
    burger.addEventListener("click", () => set(!menu.classList.contains("open")));
    menu.addEventListener("click", (e) => { if (e.target.closest("a")) set(false); });
    document.addEventListener("keydown", (e) => { if (e.key === "Escape") set(false); });
  }

  /* peraga proyek unggulan */
  const tabs = $$(".tabs [role=tab]"), panels = $$(".panel"), pause = $(".pause"), cmd = $("#cmd-text");
  const DUR = 6000;
  let cur = 0, timer = null, playing = false, poseT = null;
  const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const bot = $(".mascot.main");
  /* maskot: mengetik dulu, lalu pose selesai */
  const act = () => {
    if (!bot) return; clearTimeout(poseT);
    if (still) { bot.dataset.pose = "sukses"; return; }
    bot.dataset.pose = "kerja"; poseT = setTimeout(() => { bot.dataset.pose = "sukses"; }, 2400);
  };
  const show = (i, focus) => {
    cur = (i + tabs.length) % tabs.length;
    tabs.forEach((t, k) => { t.setAttribute("aria-selected", String(k === cur)); t.tabIndex = k === cur ? 0 : -1; });
    panels.forEach((p, k) => { p.hidden = k !== cur; });
    if (cmd) cmd.textContent = "gh repo clone " + tabs[cur].dataset.repo;
    act();
    if (focus) tabs[cur].focus();
    /* gulir hanya baris tab; scrollIntoView ikut menggulir halaman */
    const box = tabs[cur].parentElement, a = tabs[cur].offsetLeft - box.offsetLeft, b = a + tabs[cur].offsetWidth;
    if (a < box.scrollLeft) box.scrollLeft = a - 8; else if (b > box.scrollLeft + box.clientWidth) box.scrollLeft = b - box.clientWidth + 8;
  };
  const ring = () => { if (!pause) return; pause.classList.remove("run"); void pause.offsetWidth; if (playing) pause.classList.add("run"); };
  const play = (on) => {
    playing = on; clearInterval(timer);
    if (on) timer = setInterval(() => { show(cur + 1); ring(); }, DUR);
    if (pause) {
      pause.style.setProperty("--dur", DUR + "ms");
      pause.setAttribute("aria-label", on ? "Jeda pergantian otomatis" : "Putar pergantian otomatis");
      $(".i-pause", pause).toggleAttribute("hidden", !on); $(".i-play", pause).toggleAttribute("hidden", on);
    }
    ring();
  };
  if (tabs.length) {
    tabs.forEach((t, i) => t.addEventListener("click", () => { show(i); play(false); }));
    $(".tabs").addEventListener("keydown", (e) => {
      const d = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0;
      if (!d) return; e.preventDefault(); show(cur + d, true); play(false);
    });
    if (pause) { pause.hidden = false; pause.addEventListener("click", () => play(!playing)); }
    show(0); play(!still);
    document.addEventListener("visibilitychange", () => { if (document.hidden && playing) play(false); });
  }

  /* salin perintah */
  const copy = $("#copy");
  if (copy && cmd) copy.addEventListener("click", async () => {
    const label = $("span", copy), old = label.textContent;
    try { await navigator.clipboard.writeText(cmd.textContent); label.textContent = "Tersalin"; }
    catch { label.textContent = "Gagal menyalin"; }
    setTimeout(() => { label.textContent = old; }, 1600);
  });

  /* saring proyek */
  const cats = $$(".cats button"), cards = $$(".cards .card"), empty = $(".empty");
  cats.forEach((b) => b.addEventListener("click", () => {
    const c = b.dataset.cat; let n = 0;
    cats.forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
    cards.forEach((k) => { const on = c === "semua" || k.dataset.cat === c; k.hidden = !on; if (on) n++; });
    if (empty) empty.hidden = n > 0;
  }));

  /* galeri tangkapan layar */
  const dlg = $("dialog.shots");
  if (dlg && dlg.showModal) {
    const img = $("img", dlg), title = $("h3", dlg), count = $(".count", dlg), prev = $(".prev", dlg), next = $(".next", dlg);
    let list = [], at = 0, name = "";
    const draw = () => {
      img.src = list[at]; img.alt = `Tangkapan layar ${name}, gambar ${at + 1} dari ${list.length}`;
      count.textContent = `${at + 1} / ${list.length}`;
      prev.disabled = at === 0; next.disabled = at === list.length - 1;
      $(".nav", dlg).hidden = list.length < 2;
    };
    $$("[data-shots]").forEach((b) => b.addEventListener("click", () => {
      list = b.dataset.shots.split(","); at = 0; name = b.dataset.name; title.textContent = name; draw(); dlg.showModal();
    }));
    prev.addEventListener("click", () => { if (at > 0) { at--; draw(); } });
    next.addEventListener("click", () => { if (at < list.length - 1) { at++; draw(); } });
    $(".close", dlg).addEventListener("click", () => dlg.close());
    dlg.addEventListener("click", (e) => { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener("keydown", (e) => { if (e.key === "ArrowLeft") prev.click(); if (e.key === "ArrowRight") next.click(); });
  } else {
    $$("[data-shots]").forEach((b) => b.addEventListener("click", () => { location.href = b.dataset.shots.split(",")[0]; }));
  }
})();
