/* BodhiCubs Christmas Special: read-along audio stories, Santa's Sleigh Push game, 12 Days checklist.
   Built pages: /christmas/**  (see _tools/build_seo_pages.py -> christmas_pages). No libraries, no tracking beyond GA events. */
(function () {
  "use strict";
  var RM = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  function ev(name, p) { try { window.gtag && gtag("event", name, p || {}); } catch (e) {} }
  function store(k, v) { try { if (v === undefined) return JSON.parse(localStorage.getItem(k) || "null"); localStorage.setItem(k, JSON.stringify(v)); } catch (e) { return null; } }
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }

  /* ---------------- voice: recorded kid-voice clip if we have one, else the browser voice (US English) ---------------- */
  var synth = window.speechSynthesis, voice = null, curAudio = null, noVoice = false;
  function pickVoice() {
    if (!synth) return null;
    var vs = synth.getVoices() || [], pref = ["Samantha", "Google US English", "Microsoft Aria", "Microsoft Jenny", "Microsoft Ana", "Allison", "Ava", "Karen"];
    for (var i = 0; i < pref.length; i++) for (var j = 0; j < vs.length; j++) if (vs[j].name.indexOf(pref[i]) === 0 && /^en/i.test(vs[j].lang)) return vs[j];
    for (j = 0; j < vs.length; j++) if (/en[-_]US/i.test(vs[j].lang)) return vs[j];
    for (j = 0; j < vs.length; j++) if (/^en/i.test(vs[j].lang)) return vs[j];
    return null;
  }
  if (synth) { voice = pickVoice(); try { synth.onvoiceschanged = function () { voice = pickVoice(); }; } catch (e) {} }
  function stopVoice() {
    if (curAudio) { try { curAudio.__stop = 1; curAudio.pause(); } catch (e) {} curAudio = null; }
    try { synth && synth.cancel(); } catch (e) {}
  }
  function speakTTS(text, done) {
    if (!synth) { noVoice = true; setTimeout(done, 500 + text.length * 65); return; }
    var u = new SpeechSynthesisUtterance(text.replace(/"/g, "")), fired = false;
    if (voice) { u.voice = voice; u.lang = voice.lang; } else u.lang = "en-US";
    u.rate = 0.9; u.pitch = 1.08;
    /* safety net: some devices never fire onend (no voices installed) – move on after a generous wait */
    var t0 = Date.now(), est = 500 + text.length * 65;
    var guard = setTimeout(function () { fin(); }, Math.max(4500, text.length * 110));
    function fin() { if (!fired) { fired = true; clearTimeout(guard); done(); } }
    /* if speaking fails (no voice on this device), keep a reading pace so the highlight still moves line by line */
    function fail() { if (fired) return; noVoice = true; clearTimeout(guard); setTimeout(fin, Math.max(0, est - (Date.now() - t0))); }
    u.onend = function () { if (Date.now() - t0 < 250 && text.length > 25) fail(); else fin(); };
    u.onerror = function (e) { if (e && (e.error === "interrupted" || e.error === "canceled")) fin(); else fail(); };
    try { synth.speak(u); } catch (e) { fail(); }
  }
  function say(text, hash, hasClip, done) {
    if (hasClip) {
      var a = new Audio("/audio/en/" + hash + ".mp3"); curAudio = a;
      a.onended = function () { if (!a.__stop) done(); };
      a.onerror = function () { if (!a.__stop) speakTTS(text, done); };
      var p = a.play(); if (p && p.catch) p.catch(function () { if (!a.__stop) speakTTS(text, done); });
    } else speakTTS(text, done);
  }

  /* ---------------- read-along story player ---------------- */
  $$(".story").forEach(function (box) {
    var lines = $$(".ln", box), btn = $(".stPlay", box), rst = $(".stRestart", box), bar = $(".stBar i", box),
      status = $(".stStatus", box), talk = document.getElementById("talk"), i = 0, playing = false, token = 0, started = false;
    if (!synth && !box.querySelector('.ln[data-clip="1"]')) status.textContent = "Your browser can't read aloud. Read it together instead – the words are all here!";
    function label() { btn.innerHTML = playing ? "⏸ Pause" : (i > 0 && i < lines.length ? "▶ Keep listening" : "▶ Listen to the story"); btn.setAttribute("aria-pressed", playing ? "true" : "false"); }
    function mark() {
      lines.forEach(function (l, k) { l.classList.toggle("on", k === i && playing); l.classList.toggle("done", k < i); });
      bar.style.width = Math.round(100 * i / lines.length) + "%";
      var cur = lines[i];
      if (playing && cur) { var r = cur.getBoundingClientRect(); if (r.top < 80 || r.bottom > innerHeight - 40) cur.scrollIntoView({ block: "center", behavior: RM ? "auto" : "smooth" }); }
    }
    function next(t) {
      if (t !== token || !playing) return;
      if (i >= lines.length) {
        playing = false; i = lines.length; mark(); label();
        status.textContent = "The end! Now talk about it together 👇";
        if (talk) { talk.classList.add("pop"); talk.scrollIntoView({ block: "center", behavior: RM ? "auto" : "smooth" }); }
        ev("story_complete", { story: box.dataset.slug });
        return;
      }
      mark();
      if (noVoice) status.textContent = "No voice on this device, so read it together as the lines light up 📖";
      var l = lines[i];
      say(l.textContent, l.dataset.h, l.dataset.clip === "1", function () { if (t !== token) return; i++; setTimeout(function () { next(t); }, 180); });
    }
    function play() {
      if (i >= lines.length) i = 0;
      playing = true; token++; label(); status.textContent = "";
      if (!started) { started = true; ev("story_play", { story: box.dataset.slug }); }
      next(token);
    }
    function pause() { playing = false; token++; stopVoice(); mark(); label(); }
    btn.addEventListener("click", function () { playing ? pause() : play(); });
    rst.addEventListener("click", function () { pause(); i = 0; mark(); play(); });
    lines.forEach(function (l, k) {
      l.setAttribute("tabindex", "0"); l.setAttribute("role", "button"); l.setAttribute("aria-label", "Read from here: " + l.textContent);
      function go() { pause(); i = k; play(); }
      l.addEventListener("click", go);
      l.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); go(); } });
    });
    window.addEventListener("pagehide", stopVoice);
    label();
  });

  /* ---------------- Santa's Sleigh Push (forces & motion) ---------------- */
  var game = document.getElementById("sleighGame");
  if (game) (function () {
    var cv = $("canvas", game), cx = cv.getContext("2d"), W = 800, H = 360, X0 = 90, GROUND = 280, K = 1.7;
    var SURF = {
      snow: { name: "Snow", em: "❄️", mu: 0.1, col: "#f4f8ff", edge: "#cfdcef", tip: "Snow has some friction." },
      ice: { name: "Ice", em: "🧊", mu: 0.035, col: "#bfe6ff", edge: "#86c3ea", tip: "Ice is smooth: very little friction, so the sleigh slides far." },
      grass: { name: "Grass & mud", em: "🌱", mu: 0.28, col: "#7fb069", edge: "#5d8a4a", tip: "Grass and mud are rough: lots of friction, so the sleigh stops fast." }
    };
    var push = 5, round = 0, rounds = 8, two = false, turn = 0, scores = [0, 0], st = null, anim = null, busy = false;
    var el = {
      push: $("#spPush", game), pushOut: $("#spPushOut", game), go: $("#spGo", game), msg: $("#spMsg", game), info: $("#spInfo", game),
      score: $("#spScore", game), mode: $$('input[name="spMode"]', game), again: $("#spAgain", game), minus: $("#spMinus", game), plus: $("#spPlus", game)
    };
    var NAMES = ["🧒 Kid", "🧑 Grown-up"];
    function dist(p, presents, s) { var m = 1 + 0.45 * presents; return 0.62 * p * p / (m * m * SURF[s].mu); }
    function newRound() {
      var keys = round < 2 ? ["snow"] : round < 4 ? ["snow", "ice"] : ["snow", "ice", "grass"], tries = 0, s, pr, p, d;
      do { s = keys[Math.floor(Math.random() * keys.length)]; pr = Math.floor(Math.random() * (round < 1 ? 1 : 3)); p = 2 + Math.floor(Math.random() * 8); d = dist(p, pr, s); tries++; }
      while ((d < 170 || d > 600) && tries < 200);
      st = { s: s, pr: pr, target: d, zone: Math.max(26, d * 0.1), x: 0, shot: null };
      el.info.innerHTML = "<b>" + SURF[s].em + " " + SURF[s].name + "</b> · " + (pr ? pr + " sack" + (pr > 1 ? "s" : "") + " of presents 🎁" : "empty sleigh") +
        (two ? " · <b>" + NAMES[turn] + "'s turn</b>" : "") + "<br><small>" + SURF[s].tip + (pr ? " Presents make the sleigh heavier, so it needs a bigger push." : "") + "</small>";
      el.msg.textContent = "Pick how hard to push, then press Push! Try to stop at the house.";
      draw(); updScore();
    }
    function updScore() {
      if (two) el.score.textContent = NAMES[0] + ": " + scores[0] + " ⭐   " + NAMES[1] + ": " + scores[1] + " ⭐   (round " + Math.min(round + 1, rounds) + " of " + rounds + ")";
      else el.score.textContent = "Stars: " + scores[0] + " ⭐   Round " + Math.min(round + 1, rounds) + " of " + rounds + ((store("bc_sleigh_best") || 0) ? "   Best: " + store("bc_sleigh_best") + " ⭐" : "");
    }
    function arrow(x, y, len, col) {
      cx.strokeStyle = col; cx.fillStyle = col; cx.lineWidth = 7; cx.lineCap = "round";
      cx.beginPath(); cx.moveTo(x - len, y); cx.lineTo(x - 10, y); cx.stroke();
      cx.beginPath(); cx.moveTo(x, y); cx.lineTo(x - 18, y - 12); cx.lineTo(x - 18, y + 12); cx.closePath(); cx.fill();
    }
    function sleigh(x, pr) {
      var y = GROUND; cx.save(); cx.translate(x, y); cx.scale(K, K); cx.translate(-x, -y);
      cx.fillStyle = "#6b3b12"; cx.fillRect(x - 34, y - 6, 74, 5);                       // runner
      cx.beginPath(); cx.arc(x + 40, y - 14, 10, -Math.PI / 2, Math.PI / 2); cx.lineWidth = 5; cx.strokeStyle = "#6b3b12"; cx.stroke();
      cx.fillStyle = "#d6323c"; cx.beginPath(); cx.moveTo(x - 34, y - 12); cx.lineTo(x + 32, y - 12); cx.lineTo(x + 38, y - 36); cx.lineTo(x - 26, y - 46); cx.lineTo(x - 36, y - 40); cx.closePath(); cx.fill();
      cx.fillStyle = "#fcc42e"; cx.fillRect(x - 30, y - 22, 60, 4);
      var cols = ["#2e8b57", "#3b6fd8", "#f2a71b"];
      for (var k = 0; k < pr; k++) { cx.fillStyle = cols[k]; cx.fillRect(x - 24 + k * 18, y - 66 - (k % 2) * 6, 22, 22); cx.fillStyle = "#fff"; cx.fillRect(x - 14 + k * 18, y - 66 - (k % 2) * 6, 3, 22); }
      cx.restore();
    }
    function house(x) {
      var y = GROUND; cx.save(); cx.translate(x, y); cx.scale(K, K); cx.translate(-x, -y);
      cx.fillStyle = "#8a4b2a"; cx.fillRect(x - 34, y - 56, 68, 56);
      cx.fillStyle = "#4a2a7a"; cx.beginPath(); cx.moveTo(x - 44, y - 54); cx.lineTo(x, y - 92); cx.lineTo(x + 44, y - 54); cx.closePath(); cx.fill();
      cx.fillStyle = "#fff"; cx.fillRect(x - 46, y - 58, 92, 6);
      cx.fillStyle = "#ffd75e"; cx.fillRect(x - 22, y - 42, 16, 16); cx.fillRect(x + 8, y - 42, 16, 16);
      cx.fillStyle = "#5b2d14"; cx.fillRect(x - 6, y - 22, 14, 22);
      cx.fillStyle = "#a33"; cx.fillRect(x + 16, y - 92, 12, 24);
      cx.restore();
    }
    function draw() {
      var g = cx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, "#14244f"); g.addColorStop(1, "#3c5a9a");
      cx.fillStyle = g; cx.fillRect(0, 0, W, H);
      cx.fillStyle = "#fff"; for (var k = 0; k < 40; k++) { var sx = (k * 7919 + 13) % W, sy = (k * k * 37 + k * 11) % 130; cx.fillRect(sx, sy, k % 3 ? 2 : 3, k % 3 ? 2 : 3); }
      cx.beginPath(); cx.arc(700, 60, 26, 0, 7); cx.fillStyle = "#fff6c8"; cx.fill();
      if (!st) return;
      var S = SURF[st.s];
      cx.fillStyle = S.col; cx.fillRect(0, GROUND, W, H - GROUND);
      cx.fillStyle = S.edge; cx.fillRect(0, GROUND, W, 5);
      if (st.s === "ice") { cx.strokeStyle = "#ffffffaa"; cx.lineWidth = 3; for (k = 0; k < 8; k++) { cx.beginPath(); cx.moveTo(40 + k * 100, GROUND + 30); cx.lineTo(80 + k * 100, GROUND + 22); cx.stroke(); } }
      if (st.s === "grass") { cx.fillStyle = "#6b4a2a"; for (k = 0; k < 16; k++) cx.fillRect(20 + k * 50, GROUND + 26 + (k % 3) * 12, 26, 8); }
      var tx = X0 + st.target;
      cx.fillStyle = "#ffe36e55"; cx.fillRect(tx - st.zone, GROUND - 6, st.zone * 2, 16);
      house(tx);
      cx.fillStyle = "#1d6b3a"; cx.beginPath(); cx.moveTo(4, GROUND); cx.lineTo(26, GROUND - 90); cx.lineTo(48, GROUND); cx.closePath(); cx.fill();
      sleigh(X0 + st.x, st.pr);
      if (!busy && !st.shot) arrow(X0 - 62, GROUND - 40, 20 + push * 7, "#ffb02e");
      cx.fillStyle = "#fff"; cx.font = "bold 26px Trebuchet MS, sans-serif"; cx.fillText(S.em + " " + S.name, 14, 36);
    }
    function chime(ok) {
      try {
        var A = window.AudioContext || window.webkitAudioContext; if (!A) return; var a = chime.a || (chime.a = new A());
        (ok ? [784, 988, 1175] : [330, 262]).forEach(function (f, k) { var o = a.createOscillator(), v = a.createGain(); o.frequency.value = f; o.type = "triangle";
          v.gain.setValueAtTime(0.0001, a.currentTime + k * 0.12); v.gain.exponentialRampToValueAtTime(0.12, a.currentTime + k * 0.12 + 0.02); v.gain.exponentialRampToValueAtTime(0.0001, a.currentTime + k * 0.12 + 0.3);
          o.connect(v); v.connect(a.destination); o.start(a.currentTime + k * 0.12); o.stop(a.currentTime + k * 0.12 + 0.32); });
      } catch (e) {}
    }
    function result() {
      var d = dist(push, st.pr, st.s), off = d - st.target, a = Math.abs(off), stars = a <= st.zone ? 3 : a <= st.zone * 2.2 ? 1 : 0, who = two ? turn : 0;
      scores[who] += stars;
      var t;
      if (stars === 3) t = "🎉 Perfect delivery! The sleigh stopped at the house. +3 ⭐";
      else if (off < 0) t = (stars ? "So close! +1 ⭐ " : "Too short. ") + "The sleigh stopped before the house. A bigger push gives it more speed, so friction takes longer to stop it.";
      else t = (stars ? "So close! +1 ⭐ " : "Too far! ") + "The sleigh slid past the house. A smaller push would let friction stop it sooner.";
      el.msg.textContent = t; chime(stars === 3);
      ev("sleigh_round", { surface: st.s, stars: stars, mode: two ? "2p" : "1p" });
      round++;
      if (round >= rounds) {
        var end;
        if (two) end = scores[0] === scores[1] ? "It's a tie! Everyone gets a candy cane 🍬" : (scores[0] > scores[1] ? NAMES[0] : NAMES[1]) + " wins! 🏆";
        else { var best = store("bc_sleigh_best") || 0; if (scores[0] > best) store("bc_sleigh_best", scores[0]); end = "You earned " + scores[0] + " of " + rounds * 3 + " stars! " + (scores[0] > best && best ? "New best! " : "") + "🎄"; }
        el.msg.textContent = t + " — Game over: " + end; el.again.hidden = false; el.go.disabled = true; updScore(); return;
      }
      setTimeout(function () { if (two) turn = 1 - turn; newRound(); el.go.disabled = false; el.go.focus({ preventScroll: true }); }, 2600);
      updScore();
    }
    function shoot() {
      if (busy || !st || round >= rounds) return;
      busy = true; el.go.disabled = true;
      var d = dist(push, st.pr, st.s), shown = Math.min(d, W - X0 + 60), T = RM ? 300 : Math.max(800, Math.min(2600, 500 + shown * 3)), t0 = null;
      st.shot = d;
      function step(ts) {
        if (t0 === null) t0 = ts;
        var u = Math.min(1, (ts - t0) / T); st.x = shown * (1 - (1 - u) * (1 - u)); draw();
        if (u < 1) anim = requestAnimationFrame(step); else { busy = false; result(); }
      }
      anim = requestAnimationFrame(step);
    }
    function setPush(v) { push = Math.max(1, Math.min(10, v)); el.push.value = push; el.pushOut.textContent = push + (push < 4 ? " (gentle)" : push < 8 ? " (medium)" : " (strong)"); if (!busy) draw(); }
    function start() {
      two = el.mode.some(function (m) { return m.checked && m.value === "2"; });
      rounds = two ? 10 : 8; round = 0; turn = 0; scores = [0, 0]; el.again.hidden = true; el.go.disabled = false; busy = false; if (anim) cancelAnimationFrame(anim);
      newRound();
    }
    el.push.addEventListener("input", function () { setPush(+el.push.value); });
    el.minus.addEventListener("click", function () { setPush(push - 1); });
    el.plus.addEventListener("click", function () { setPush(push + 1); });
    el.go.addEventListener("click", shoot);
    el.again.addEventListener("click", start);
    el.mode.forEach(function (m) { m.addEventListener("change", start); });
    setPush(5); start();
  })();

  /* ---------------- 12 Days checklist ---------------- */
  var days = $$(".dayCk");
  if (days.length) {
    var done = store("bc_12days") || {}, prog = document.getElementById("dayProg"), fin = document.getElementById("dayFinish");
    function upd() {
      var n = days.filter(function (c) { return c.checked; }).length;
      prog.textContent = n + " of " + days.length + " days done" + (n ? " ⭐".repeat(Math.min(n, 12)) : "");
      fin.hidden = n < days.length;
    }
    days.forEach(function (c) {
      c.checked = !!done[c.value];
      c.addEventListener("change", function () { done[c.value] = c.checked; store("bc_12days", done); c.closest(".day").classList.toggle("ok", c.checked); if (c.checked) ev("christmas_day_done", { day: c.value }); upd(); });
      c.closest(".day").classList.toggle("ok", c.checked);
    });
    upd();
  }
  var pr = document.getElementById("printDays"); if (pr) pr.addEventListener("click", function () { window.print(); });

  /* copy teacher note */
  var cp = document.getElementById("copyNote");
  if (cp) cp.addEventListener("click", function () {
    var t = document.getElementById("noteText").innerText;
    function ok() { cp.textContent = "✅ Copied!"; setTimeout(function () { cp.textContent = "📋 Copy the note"; }, 2500); }
    try { navigator.clipboard.writeText(t).then(ok, function () { fallback(); }); } catch (e) { fallback(); }
    function fallback() { var r = document.createRange(); r.selectNodeContents(document.getElementById("noteText")); var s = getSelection(); s.removeAllRanges(); s.addRange(r); cp.textContent = "Selected – press Ctrl+C / ⌘C"; }
  });
})();
