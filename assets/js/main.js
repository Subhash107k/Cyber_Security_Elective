/**
 * Interactive helpers for the Cybersecurity & Cryptography Learning Portfolio.
 * No external dependencies; degrades cleanly if JavaScript is disabled.
 */

(function () {
  "use strict";

  /* 1. Mobile Navigation Toggle */
  function initMobileNav() {
    var toggle = document.querySelector("[data-nav-toggle]");
    var nav = document.getElementById("primary-nav");
    if (!toggle || !nav) return;

    toggle.addEventListener("click", function () {
      var expanded = toggle.getAttribute("aria-expanded") === "true";
      toggle.setAttribute("aria-expanded", String(!expanded));
      nav.classList.toggle("is-open", !expanded);
    });
  }

  /* 2. Copy-to-Clipboard Buttons on Code Blocks */
  function initCopyButtons() {
    var buttons = document.querySelectorAll("[data-copy-code]");
    buttons.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var block = btn.closest(".code-block");
        var codeEl = block ? block.querySelector("pre code") : null;
        if (!codeEl) return;

        var text = codeEl.textContent || "";
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).then(
            function () {
              showCopied(btn);
            },
            function () {
              fallbackCopy(text, btn);
            }
          );
        } else {
          fallbackCopy(text, btn);
        }
      });
    });
  }

  function fallbackCopy(text, btn) {
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "absolute";
    ta.style.left = "-9999px";
    document.body.appendChild(ta);
    ta.select();
    try {
      document.execCommand("copy");
      showCopied(btn);
    } catch (_e) {
      btn.textContent = "Copy failed";
    }
    document.body.removeChild(ta);
  }

  function showCopied(btn) {
    var original = btn.getAttribute("data-label") || "Copy";
    btn.setAttribute("data-label", original);
    btn.textContent = "Copied!";
    window.setTimeout(function () {
      btn.textContent = original;
    }, 1800);
  }

  /* 3. Expand / Collapse All Review Answers */
  function initAnswerToggles() {
    var container = document.querySelector("[data-answers-section]");
    if (!container) return;

    var toggleBtn = container.querySelector("[data-toggle-all-answers]");
    var detailsList = Array.prototype.slice.call(
      container.querySelectorAll("details.answer-item")
    );
    if (!toggleBtn || detailsList.length === 0) return;

    function syncButtonLabel() {
      var allOpen = detailsList.every(function (d) {
        return d.open;
      });
      toggleBtn.textContent = allOpen ? "Hide all answers" : "Expand all answers";
      toggleBtn.setAttribute("aria-expanded", String(allOpen));
    }

    toggleBtn.addEventListener("click", function () {
      var allOpen = detailsList.every(function (d) {
        return d.open;
      });
      detailsList.forEach(function (d) {
        d.open = !allOpen;
      });
      syncButtonLabel();
    });

    detailsList.forEach(function (d) {
      d.addEventListener("toggle", syncButtonLabel);
    });

    syncButtonLabel();
  }

  /* 4. Accessible OS Command Tabs (Linux/Kali vs. Windows PowerShell) */
  function initOsTabs() {
    var tabGroups = document.querySelectorAll("[data-os-tabs]");
    tabGroups.forEach(function (group) {
      var tabs = Array.prototype.slice.call(group.querySelectorAll('[role="tab"]'));
      var panels = Array.prototype.slice.call(group.querySelectorAll('[role="tabpanel"]'));

      function activateTab(tab) {
        var targetId = tab.getAttribute("aria-controls");
        tabs.forEach(function (t) {
          var isSelected = t === tab;
          t.setAttribute("aria-selected", String(isSelected));
          t.setAttribute("tabindex", isSelected ? "0" : "-1");
        });
        panels.forEach(function (p) {
          p.hidden = p.id !== targetId;
        });
      }

      tabs.forEach(function (tab, index) {
        tab.addEventListener("click", function () {
          activateTab(tab);
        });
        tab.addEventListener("keydown", function (event) {
          if (event.key === "ArrowRight") {
            event.preventDefault();
            var next = tabs[(index + 1) % tabs.length];
            activateTab(next);
            next.focus();
          } else if (event.key === "ArrowLeft") {
            event.preventDefault();
            var prev = tabs[(index - 1 + tabs.length) % tabs.length];
            activateTab(prev);
            prev.focus();
          }
        });
      });
    });
  }

  /* 5. Active Table of Contents Highlight on Day Pages */
  function initTocHighlight() {
    var tocLinks = Array.prototype.slice.call(document.querySelectorAll(".toc-list a"));
    if (tocLinks.length === 0 || typeof IntersectionObserver === "undefined") return;

    var sections = tocLinks
      .map(function (link) {
        var id = link.getAttribute("href");
        if (!id || id.charAt(0) !== "#") return null;
        var el = document.getElementById(id.slice(1));
        return el ? { el: el, link: link } : null;
      })
      .filter(Boolean);

    if (sections.length === 0) return;

    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            tocLinks.forEach(function (l) {
              l.classList.remove("active");
            });
            var match = sections.find(function (s) {
              return s.el === entry.target;
            });
            if (match) match.link.classList.add("active");
          }
        });
      },
      { rootMargin: "-18% 0px -70% 0px", threshold: 0 }
    );

    sections.forEach(function (s) {
      observer.observe(s.el);
    });
  }

  /* 6a. Fold the "On This Page" list on small screens (the CSS shows the button there) */
  function initTocToggle() {
    var sidebar = document.querySelector(".toc-sidebar");
    var title = sidebar && sidebar.querySelector(".toc-title");
    var list = sidebar && sidebar.querySelector(".toc-list");
    if (!title || !list) return;

    var label = document.createElement("span");
    label.textContent = title.textContent;

    var button = document.createElement("button");
    button.type = "button";
    button.className = "toc-toggle";
    button.textContent = title.textContent;
    list.id = "toc-list";
    button.setAttribute("aria-controls", list.id);

    function setOpen(open) {
      sidebar.classList.toggle("is-open", open);
      button.setAttribute("aria-expanded", String(open));
    }

    title.textContent = "";
    title.appendChild(label);
    title.appendChild(button);
    sidebar.classList.add("has-toggle");
    setOpen(false);

    button.addEventListener("click", function () {
      setOpen(!sidebar.classList.contains("is-open"));
    });
    list.addEventListener("click", function (event) {
      if (event.target.closest("a")) setOpen(false);
    });
  }

  /* 6b. Home page day list and topic search, built from site-data.js */
  function initHomeDirectory() {
    var list = document.getElementById("day-list");
    var searchInput = document.getElementById("topic-search");
    var statusEl = document.getElementById("search-status");
    if (!list || !searchInput || !statusEl || !window.SITE_DATA) return;

    var days = window.SITE_DATA.days;

    function create(tag, className, text) {
      var el = document.createElement(tag);
      if (className) el.className = className;
      if (text) el.textContent = text;
      return el;
    }

    function createRow(day, query) {
      var row = create("article", "day-row");
      var number = create("span", "day-number", String(day.number));
      number.setAttribute("aria-hidden", "true");

      var body = create("div");
      var heading = create("h3");
      var titleLink = create("a");
      titleLink.href = day.path;
      titleLink.appendChild(create("span", "sr-only", "Day " + day.number + ": "));
      titleLink.appendChild(document.createTextNode(day.title));
      heading.appendChild(titleLink);

      var links = create("div", "day-links");
      var open = create("a", "btn btn-outline btn-sm", "Read Day " + day.number);
      open.href = day.path;
      links.appendChild(open);
      links.appendChild(create("span", "", day.labLabel));

      body.appendChild(heading);
      body.appendChild(create("p", "day-summary", day.summary));
      body.appendChild(links);

      var topics = create("ul", "topic-links");
      topics.setAttribute("aria-label", "Topics in Day " + day.number);
      day.topics.forEach(function (topic) {
        var isMatch = query.length >= 2 && topic.label.toLowerCase().indexOf(query) !== -1;
        var link = create("a", isMatch ? "is-match" : "", topic.label);
        link.href = day.path + "#" + topic.anchor;
        var item = create("li");
        item.appendChild(link);
        topics.appendChild(item);
      });

      row.appendChild(number);
      row.appendChild(body);
      row.appendChild(topics);
      return row;
    }

    function matches(day, query) {
      return ["day " + day.number, day.title, day.categoryLabel, day.summary]
        .concat(day.tags, day.topics.map(function (topic) { return topic.label; }))
        .join(" ")
        .toLowerCase()
        .indexOf(query) !== -1;
    }

    function render() {
      var typed = searchInput.value.trim();
      var query = typed.toLowerCase();
      var found = days.filter(function (day) { return matches(day, query); });

      list.textContent = "";
      found.forEach(function (day) { list.appendChild(createRow(day, query)); });

      if (found.length === 0) {
        list.appendChild(create("p", "no-results", "Nothing matches that yet. Try CIA, Caesar, XOR, nonce, AES or OpenSSL."));
      }
      statusEl.textContent = query
        ? found.length + " of " + days.length + " days match “" + typed + "”"
        : "";
    }

    searchInput.addEventListener("input", render);
    render();
  }

  /* 6c. Home page cipher slide: the lower alphabet moves by the key */
  function initCipherSlide() {
    var slide = document.getElementById("cipher-slide");
    if (!slide) return;

    var input = document.getElementById("cipher-text");
    var output = document.getElementById("cipher-output");
    var keyEl = document.getElementById("cipher-key");
    var key = 3;

    function letter(index) {
      return String.fromCharCode(65 + (index % 26));
    }

    function createRow(className, count) {
      var row = document.createElement("div");
      row.className = className;
      for (var i = 0; i < count; i++) {
        var cell = document.createElement("span");
        cell.textContent = letter(i);
        row.appendChild(cell);
      }
      return row;
    }

    var plainRow = createRow("cipher-row", 26);
    var keyRow = createRow("cipher-row cipher-row-key", 52); // two alphabets, so it can slide past Z
    var frame = document.createElement("div");
    frame.className = "cipher-window";
    frame.appendChild(keyRow);
    slide.appendChild(plainRow);
    slide.appendChild(frame);

    function update() {
      var used = {};
      output.textContent = input.value.toUpperCase().replace(/[A-Z]/g, function (ch) {
        var index = ch.charCodeAt(0) - 65;
        used[index] = true;
        return letter(index + key);
      });
      keyEl.textContent = String(key);
      keyRow.style.transform = "translateX(" + (-100 * key) / 52 + "%)";
      Array.prototype.forEach.call(plainRow.children, function (cell, i) {
        cell.classList.toggle("is-used", Boolean(used[i]));
      });
      Array.prototype.forEach.call(keyRow.children, function (cell, i) {
        cell.classList.toggle("is-used", i >= key && Boolean(used[i - key]));
      });
    }

    input.addEventListener("input", update);
    document.querySelectorAll("[data-cipher-step]").forEach(function (button) {
      button.addEventListener("click", function () {
        key = (key + Number(button.getAttribute("data-cipher-step")) + 26) % 26;
        update();
      });
    });

    // Start at A = A, then slide to the first key once the page has drawn.
    slide.getBoundingClientRect();
    window.requestAnimationFrame(update);
  }

  /* 7. Day 1 Interactive Scenario Match Checker */
  function initDay1Check() {
    var box = document.getElementById("day1-match-check");
    if (!box) return;

    var btn = document.getElementById("day1-run-check");
    var badge = document.getElementById("day1-match-badge");
    var outputEl = document.getElementById("day1-check-output");

    var items = [
      { id: "d1-q1", label: "Student marks label", expected: "Confidential", hint: "Private academic records for authorized groups" },
      { id: "d1-q2", label: "Hospital ransomware (CIA)", expected: "Availability", hint: "Systems become unreachable during care" },
      { id: "d1-q3", label: "Secretly altering a grade (CIA)", expected: "Integrity", hint: "Data accuracy is tampered with" },
      { id: "d1-q4", label: "Missing MFA on portal (AAA)", expected: "Authentication", hint: "Identity proof relied on single factor" }
    ];

    function runCheck() {
      var matched = 0;
      var lines = [];
      items.forEach(function (item) {
        var sel = document.getElementById(item.id);
        var val = sel ? sel.value : "";
        var ok = val === item.expected;
        if (ok) matched += 1;
        lines.push(
          (ok ? "[MATCH   ] " : "[MISMATCH] ") +
            item.label +
            " -> Selected: " +
            (val || "(none)") +
            (ok ? "" : " | Expected: " + item.expected + " (" + item.hint + ")")
        );
      });

      var allOk = matched === items.length;
      if (badge) {
        badge.className = "match-status " + (allOk ? "match-ok" : "match-fail");
        badge.textContent = allOk
          ? "ALL MATCHED (" + matched + "/" + items.length + ")"
          : matched + "/" + items.length + " MATCHED — review mismatches below";
      }
      if (outputEl) {
        outputEl.textContent = lines.join("\n");
      }
    }

    if (btn) btn.addEventListener("click", runCheck);
    items.forEach(function (item) {
      var sel = document.getElementById(item.id);
      if (sel) sel.addEventListener("change", runCheck);
    });
    runCheck();
  }

  /* 8. Day 2 Interactive Caesar Shift & Expected Match Checker (Educational Toy Only) */
  function initCaesarDemo() {
    var box = document.getElementById("caesar-demo");
    if (!box) return;

    var textInput = document.getElementById("caesar-plaintext");
    var shiftInput = document.getElementById("caesar-shift");
    var expectedInput = document.getElementById("caesar-expected");
    var runBtn = document.getElementById("caesar-run-btn");
    var badge = document.getElementById("caesar-match-badge");
    var outputEl = document.getElementById("caesar-output");

    function updateCaesar() {
      var raw = (textInput.value || "").toUpperCase().replace(/[^A-Z ]/g, "").slice(0, 24);
      var k = parseInt(shiftInput.value, 10);
      if (isNaN(k)) k = 0;
      k = ((k % 26) + 26) % 26;

      var steps = [];
      var resultChars = [];

      for (var i = 0; i < raw.length; i++) {
        var ch = raw.charAt(i);
        if (ch === " ") {
          resultChars.push(" ");
          continue;
        }
        var p = ch.charCodeAt(0) - 65;
        var c = (p + k) % 26;
        var encChar = String.fromCharCode(65 + c);
        resultChars.push(encChar);
        steps.push(ch + "(" + p + ") + " + k + " mod 26 = " + c + "(" + encChar + ")");
      }

      var cipher = resultChars.join("");
      var expected = expectedInput
        ? expectedInput.value.toUpperCase().replace(/[^A-Z ]/g, "").trim()
        : "";

      var matchLine = "";
      if (badge) {
        if (!expected) {
          badge.className = "match-status match-ok";
          badge.textContent = "EXECUTED (enter an Expected Ciphertext to check match)";
        } else if (cipher === expected) {
          badge.className = "match-status match-ok";
          badge.textContent = "MATCH ✓  Actual (" + cipher + ") == Expected (" + expected + ")";
          matchLine = "\nMatch Check: [MATCH] Actual == Expected (" + expected + ")";
        } else {
          badge.className = "match-status match-fail";
          badge.textContent = "MISMATCH ✗  Actual (" + cipher + ") != Expected (" + expected + ")";
          matchLine = "\nMatch Check: [MISMATCH] Expected " + expected + ", got " + (cipher || "(empty)");
        }
      }

      outputEl.textContent =
        "Actual Ciphertext: " +
        (cipher || "(enter letters A–Z)") +
        matchLine +
        (steps.length ? "\nSteps: " + steps.join(" | ") : "");
    }

    textInput.addEventListener("input", updateCaesar);
    shiftInput.addEventListener("input", updateCaesar);
    if (expectedInput) expectedInput.addEventListener("input", updateCaesar);
    if (runBtn) runBtn.addEventListener("click", updateCaesar);
    updateCaesar();
  }

  /* 9. Day 3 Interactive Single-Byte XOR Visualizer & Match Checker (Educational Toy Only) */
  function initXorDemo() {
    var box = document.getElementById("xor-demo");
    if (!box) return;

    var charInput = document.getElementById("xor-char");
    var keyInput = document.getElementById("xor-key");
    var expectedInput = document.getElementById("xor-expected");
    var runBtn = document.getElementById("xor-run-btn");
    var badge = document.getElementById("xor-match-badge");
    var outputEl = document.getElementById("xor-output");

    function toBin8(num) {
      return ("00000000" + (num & 255).toString(2)).slice(-8);
    }

    function updateXor() {
      var ch = (charInput.value || "A").charAt(0);
      var p = ch.charCodeAt(0);
      if (p > 127) {
        badge.className = "match-status match-fail";
        badge.textContent = "Enter a single ASCII character (code 0–127)";
        outputEl.textContent = "'" + ch + "' is not an ASCII character. Try A, z, or 7.";
        return;
      }
      var k = parseInt(keyInput.value, 10);
      if (isNaN(k) || k < 0) k = 0;
      if (k > 255) k = 255;

      var c = p ^ k;
      var recovered = c ^ k;
      var printableC = c >= 32 && c <= 126 ? "'" + String.fromCharCode(c) + "'" : "(non-printable)";
      var expRaw = expectedInput ? expectedInput.value.trim() : "";
      var expNum = expRaw === "" ? NaN : parseInt(expRaw, 10);
      var roundTripOk = recovered === p;

      var checkLine = "";
      if (badge) {
        if (isNaN(expNum)) {
          badge.className = "match-status match-ok";
          badge.textContent = "ROUND-TRIP MATCH ✓  (" + c + " XOR " + k + " == " + recovered + ")";
        } else if (c === expNum && roundTripOk) {
          badge.className = "match-status match-ok";
          badge.textContent = "MATCH ✓  Ciphertext (" + c + ") == Expected (" + expNum + ") & Decrypt == '" + ch + "'";
          checkLine = "\nEncrypt Match   : [MATCH] Actual " + c + " == Expected " + expNum;
        } else {
          badge.className = "match-status match-fail";
          badge.textContent = "MISMATCH ✗  Actual Ciphertext (" + c + ") != Expected (" + expNum + ")";
          checkLine = "\nEncrypt Match   : [MISMATCH] Expected " + expNum + ", got " + c;
        }
      }

      outputEl.textContent =
        "Plaintext : '" + ch + "'  = " + String(p).padStart(3, " ") + "  = " + toBin8(p) + "\n" +
        "Keystream : key  = " + String(k).padStart(3, " ") + "  = " + toBin8(k) + "\n" +
        "------------------------------------------\n" +
        "Ciphertext: " + printableC.padEnd(4, " ") + " = " + String(c).padStart(3, " ") + "  = " + toBin8(c) + "  (P XOR K)\n" +
        "Decrypted : '" + String.fromCharCode(recovered) + "'  = " + String(recovered).padStart(3, " ") + "  = " + toBin8(recovered) + "  (C XOR K)" +
        checkLine +
        "\nDecrypt Match   : [" + (roundTripOk ? "MATCH" : "MISMATCH") + "] Recovered '" + String.fromCharCode(recovered) + "' == Original '" + ch + "'";
    }

    charInput.addEventListener("input", updateXor);
    keyInput.addEventListener("input", updateXor);
    if (expectedInput) expectedInput.addEventListener("input", updateXor);
    if (runBtn) runBtn.addEventListener("click", updateXor);
    updateXor();
  }

  /* 10. Day 4 Interactive Toy RSA Factorization & Round-Trip Match Checker (Educational Only) */
  function initRsaToyDemo() {
    var box = document.getElementById("rsa-toy-demo");
    if (!box) return;

    var nInput = document.getElementById("rsa-n");
    var eInput = document.getElementById("rsa-e");
    var mInput = document.getElementById("rsa-m");
    var runBtn = document.getElementById("rsa-run-btn");
    var badge = document.getElementById("rsa-match-badge");
    var outputEl = document.getElementById("rsa-output");

    function gcd(a, b) {
      while (b !== 0) {
        var t = a % b;
        a = b;
        b = t;
      }
      return Math.abs(a);
    }

    function modInv(a, m) {
      var m0 = m, x0 = 0, x1 = 1;
      a = ((a % m) + m) % m;
      while (a > 1) {
        if (m === 0) return null;
        var q = Math.floor(a / m);
        var t = m;
        m = a % m;
        a = t;
        t = x0;
        x0 = x1 - q * x0;
        x1 = t;
      }
      return x1 < 0 ? x1 + m0 : x1;
    }

    function modPow(base, exp, mod) {
      var result = 1;
      base = ((base % mod) + mod) % mod;
      while (exp > 0) {
        if (exp % 2 === 1) result = (result * base) % mod;
        exp = Math.floor(exp / 2);
        base = (base * base) % mod;
      }
      return result;
    }

    function runToyRsa() {
      var n = parseInt(nInput.value, 10);
      var e = parseInt(eInput.value, 10);
      var m = parseInt(mInput.value, 10);

      if (isNaN(n) || n < 15 || n > 1000000) {
        badge.className = "match-status match-fail";
        badge.textContent = "MISMATCH ✗  Enter a small composite modulus n between 15 and 1,000,000";
        outputEl.textContent = "Example values: n = 3233, e = 17, m = 65  (or n = 143, e = 7, m = 42)";
        return;
      }

      var p = null, q = null;
      for (var cand = 2; cand * cand <= n; cand++) {
        if (n % cand === 0) {
          p = cand;
          q = n / cand;
          break;
        }
      }

      // p is the smallest factor, so it is prime; q still needs checking.
      var qIsPrime = q !== null;
      for (var f = 2; qIsPrime && f * f <= q; f++) {
        if (q % f === 0) qIsPrime = false;
      }

      if (!p || p === q || !qIsPrime) {
        badge.className = "match-status match-fail";
        badge.textContent = "MISMATCH ✗  n must be a product of two distinct primes (e.g., 3233 = 53 × 61)";
        outputEl.textContent = "Could not factor n = " + n + " into two distinct primes.";
        return;
      }

      var phi = (p - 1) * (q - 1);
      if (isNaN(e) || e <= 1 || gcd(e, phi) !== 1) {
        badge.className = "match-status match-fail";
        badge.textContent = "MISMATCH ✗  Public exponent e must satisfy gcd(e, φ(n)) = 1";
        outputEl.textContent = "Factored: p = " + p + ", q = " + q + ", φ(n) = " + phi + "\ngcd(" + e + ", " + phi + ") != 1. Try e = 17 or e = 7.";
        return;
      }

      if (isNaN(m) || m < 0 || m >= n) {
        badge.className = "match-status match-fail";
        badge.textContent = "MISMATCH ✗  Message integer m must satisfy 0 <= m < n";
        outputEl.textContent = "Enter a message integer m smaller than n = " + n + " (e.g., 65).";
        return;
      }

      var d = modInv(e, phi);
      var c = modPow(m, e, n);
      var recovered = modPow(c, d, n);

      var factorOk = p * q === n;
      var invOk = (e * d) % phi === 1;
      var roundTripOk = recovered === m;
      var allOk = factorOk && invOk && roundTripOk;

      badge.className = "match-status " + (allOk ? "match-ok" : "match-fail");
      badge.textContent = allOk
        ? "ALL 3 CHECKS MATCH ✓  (n factored, d valid, decrypted m == " + m + ")"
        : "MISMATCH ✗  Check input values";

      outputEl.textContent =
        "Factored primes  : p = " + p + ", q = " + q + "  [" + (factorOk ? "MATCH" : "MISMATCH") + ": " + p + " × " + q + " == " + n + "]\n" +
        "Totient φ(n)     : (" + p + " - 1) × (" + q + " - 1) = " + phi + "\n" +
        "Recovered key d  : " + d + "  [" + (invOk ? "MATCH" : "MISMATCH") + ": (" + e + " × " + d + ") mod " + phi + " == 1]\n" +
        "Encrypt (m^e%n)  : " + m + "^" + e + " mod " + n + " = " + c + "\n" +
        "Decrypt (c^d%n)  : " + c + "^" + d + " mod " + n + " = " + recovered + "  [" + (roundTripOk ? "MATCH" : "MISMATCH") + ": Recovered == Original]";
    }

    if (runBtn) runBtn.addEventListener("click", runToyRsa);
    nInput.addEventListener("input", runToyRsa);
    eInput.addEventListener("input", runToyRsa);
    mInput.addEventListener("input", runToyRsa);
    runToyRsa();
  }

  document.addEventListener("DOMContentLoaded", function () {
    initMobileNav();
    initCopyButtons();
    initAnswerToggles();
    initOsTabs();
    initTocHighlight();
    initTocToggle();
    initHomeDirectory();
    initCipherSlide();
    initDay1Check();
    initCaesarDemo();
    initXorDemo();
    initRsaToyDemo();
  });
})();
