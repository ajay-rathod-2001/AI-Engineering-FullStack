const navToggle = document.querySelector(".nav-toggle");
const navMenu = document.querySelector(".nav-menu");
const year = document.getElementById("year");
const filters = document.querySelectorAll(".chip");
const projects = document.querySelectorAll(".project");
const form = document.getElementById("contact-form");
const status = document.getElementById("form-status");

if (year) {
  year.textContent = new Date().getFullYear();
}

navToggle?.addEventListener("click", () => {
  const open = navMenu.classList.toggle("is-open");
  navToggle.setAttribute("aria-expanded", String(open));
});

navMenu?.querySelectorAll("a").forEach((link) => {
  link.addEventListener("click", () => {
    navMenu.classList.remove("is-open");
    navToggle.setAttribute("aria-expanded", "false");
  });
});

filters.forEach((chip) => {
  chip.addEventListener("click", () => {
    filters.forEach((item) => item.classList.remove("is-active"));
    chip.classList.add("is-active");

    const filter = chip.dataset.filter;
    projects.forEach((project) => {
      const show = filter === "all" || project.dataset.category === filter;
      project.classList.toggle("is-hidden", !show);
    });
  });
});

form?.addEventListener("submit", (event) => {
  event.preventDefault();

  const data = new FormData(form);
  const name = String(data.get("name") || "").trim();
  const email = String(data.get("email") || "").trim();
  const message = String(data.get("message") || "").trim();

  if (!name || !email || !message) {
    status.textContent = "Please fill in all fields.";
    return;
  }

  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    status.textContent = "Please enter a valid email address.";
    return;
  }

  form.reset();
  status.textContent = `Thanks, ${name}. Your message is ready — this demo form stays on the page.`;
});


const dailyForm = document.getElementById("daily-form");
const explorer = document.getElementById("explorer");
const ring = document.querySelector(".cursor-ring");
const dot = document.querySelector(".cursor-dot");

function escapeHtml(value) {
  return value
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

dailyForm?.addEventListener("submit", (event) => {
  event.preventDefault();
  const data = new FormData(dailyForm);
  const name = String(data.get("fileName") || "").trim();
  const kind = String(data.get("fileKind") || "file");
  if (!name || !explorer) return;
  addEntry(name, kind, name);
  dailyForm.reset();
});

function addEntry(name, kind, path) {
  if (!explorer) return;
  const card = document.createElement("article");
  card.className = "file-card tilt reveal is-visible";
  card.dataset.kind = kind;
  const icon = kind === "folder" ? "📁" : "📄";
  const iconClass = kind === "folder" ? "file-icon folder-icon" : "file-icon";
  const shownPath = path && path !== name ? path : path || name;
  card.innerHTML = `
    <span class="${iconClass}">${icon}</span>
    <div>
      <h3>${escapeHtml(name)}</h3>
      <p>Added from PC · ${kind}</p>
      <span class="file-path">${escapeHtml(shownPath)}</span>
    </div>
  `;
  explorer.prepend(card);
}

function fileIconFor(name) {
  const lower = name.toLowerCase();
  if (lower.endsWith(".css")) return "🎨";
  if (lower.endsWith(".js") || lower.endsWith(".ts")) return "⚡";
  if (lower.endsWith(".html")) return "🌐";
  if (lower.endsWith(".md")) return "📝";
  if (lower.endsWith(".py")) return "🐍";
  return "📄";
}

function addFileList(fileList) {
  const seenFolders = new Set();
  Array.from(fileList).forEach((file) => {
    const relative = file.webkitRelativePath || file.name;
    const parts = relative.split(/[/\\]/).filter(Boolean);
    const folderName = parts.length > 1 ? parts[0] : "";
    if (folderName && !seenFolders.has(folderName)) {
      seenFolders.add(folderName);
      addEntry(folderName, "folder", relative.replace(/[/\\][^/\\]+$/, ""));
    }
    const card = document.createElement("article");
    card.className = "file-card tilt reveal is-visible";
    card.dataset.kind = "file";
    card.innerHTML = `
      <span class="file-icon">${fileIconFor(file.name)}</span>
      <div>
        <h3>${escapeHtml(file.name)}</h3>
        <p>${Math.max(1, Math.round(file.size / 1024))} KB · from PC / VS</p>
        <span class="file-path">${escapeHtml(relative)}</span>
      </div>
    `;
    explorer.prepend(card);
  });
}

const pcFiles = document.getElementById("pc-files");
const pcFolder = document.getElementById("pc-folder");
const pickFiles = document.getElementById("pick-files");
const pickFolder = document.getElementById("pick-folder");
const dropZone = document.getElementById("drop-zone");

pickFiles?.addEventListener("click", () => pcFiles?.click());
pickFolder?.addEventListener("click", () => pcFolder?.click());

pcFiles?.addEventListener("change", () => {
  if (pcFiles.files?.length) addFileList(pcFiles.files);
  pcFiles.value = "";
});

pcFolder?.addEventListener("change", () => {
  if (pcFolder.files?.length) addFileList(pcFolder.files);
  pcFolder.value = "";
});

["dragenter", "dragover"].forEach((eventName) => {
  dropZone?.addEventListener(eventName, (event) => {
    event.preventDefault();
    dropZone.classList.add("is-over");
  });
});

["dragleave", "drop"].forEach((eventName) => {
  dropZone?.addEventListener(eventName, (event) => {
    event.preventDefault();
    dropZone.classList.remove("is-over");
  });
});

const skillForm = document.getElementById("skill-form");
const skillsList = document.getElementById("skills-list");

skillForm?.addEventListener("submit", (event) => {
  event.preventDefault();
  const data = new FormData(skillForm);
  const name = String(data.get("skillName") || "").trim();
  const percent = Math.min(100, Math.max(0, Number(data.get("skillPercent") || 0)));

  if (!name || !skillsList) return;

  const article = document.createElement("article");
  article.className = "skill tilt reveal is-visible";
  article.innerHTML = `
    <div class="skill-top">
      <h3>${escapeHtml(name)}</h3>
      <span class="skill-value" data-target="${percent}">0%</span>
    </div>
    <div class="bar"><span data-width="${percent}" style="width: ${percent}%;"></span></div>
  `;
  skillsList.prepend(article);

  // Animate the percentage
  const label = article.querySelector(".skill-value");
  const bar = article.querySelector(".bar span");
  const target = Number(label.dataset.target);
  const start = performance.now();
  const duration = 1100;
  const tick = (now) => {
    const progress = Math.min((now - start) / duration, 1);
    label.textContent = `${Math.round(target * progress)}%`;
    if (progress < 1) requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);

  skillForm.reset();
});

// Scroll-triggered section theme transitions
const sections = document.querySelectorAll(".section");
const sectionObserver = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add("in-view");
      }
    });
  },
  { threshold: 0.2 }
);
sections.forEach((section) => sectionObserver.observe(section));

// Parallax effect on hero during scroll
const hero = document.querySelector(".hero");
let lastScrollY = 0;

window.addEventListener("scroll", () => {
  const scrollY = window.scrollY;
  if (scrollY > 50) {
    hero?.classList.add("scrolled");
  } else {
    hero?.classList.remove("scrolled");
  }
  lastScrollY = scrollY;
});



let mouseX = 0;
let mouseY = 0;
let ringX = 0;
let ringY = 0;

document.addEventListener("mousemove", (event) => {
  mouseX = event.clientX;
  mouseY = event.clientY;
  if (dot) {
    dot.style.left = `${mouseX}px`;
    dot.style.top = `${mouseY}px`;
  }
});

const hoverables =
  "a, button, input, textarea, select, .card, .project, .file-card, .skill, .chip";
document.addEventListener("mouseover", (event) => {
  if (event.target.closest(hoverables)) ring?.classList.add("is-hover");
});
document.addEventListener("mouseout", (event) => {
  if (event.target.closest(hoverables) && !event.relatedTarget?.closest(hoverables)) {
    ring?.classList.remove("is-hover");
  }
});

function animateCursor() {
  ringX += (mouseX - ringX) * 0.18;
  ringY += (mouseY - ringY) * 0.18;
  if (ring) {
    ring.style.left = `${ringX}px`;
    ring.style.top = `${ringY}px`;
  }
  requestAnimationFrame(animateCursor);
}
animateCursor();

document.querySelectorAll(".tilt").forEach((card) => {
  card.addEventListener("mousemove", (event) => {
    const box = card.getBoundingClientRect();
    const x = (event.clientX - box.left) / box.width - 0.5;
    const y = (event.clientY - box.top) / box.height - 0.5;
    card.style.transform = `rotateY(${x * 10}deg) rotateX(${y * -10}deg) translateY(-4px)`;
  });
  card.addEventListener("mouseleave", () => {
    card.style.transform = "";
  });
});

const revealItems = document.querySelectorAll(".reveal");
const revealObserver = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add("is-visible");
        revealObserver.unobserve(entry.target);
      }
    });
  },
  { threshold: 0.18 }
);
revealItems.forEach((item) => revealObserver.observe(item));

const skillSection = document.getElementById("skills");
let skillsPlayed = false;

function animateSkills() {
  document.querySelectorAll(".bar span").forEach((bar) => {
    bar.style.width = `${bar.dataset.width}%`;
  });
  document.querySelectorAll(".skill-value").forEach((label) => {
    const target = Number(label.dataset.target);
    const start = performance.now();
    const duration = 1100;
    const tick = (now) => {
      const progress = Math.min((now - start) / duration, 1);
      label.textContent = `${Math.round(target * progress)}%`;
      if (progress < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  });
}

if (skillSection) {
  const skillObserver = new IntersectionObserver(
    (entries) => {
      if (entries[0].isIntersecting && !skillsPlayed) {
        skillsPlayed = true;
        animateSkills();
        skillObserver.disconnect();
      }
    },
    { threshold: 0.3 }
  );
  skillObserver.observe(skillSection);
}

